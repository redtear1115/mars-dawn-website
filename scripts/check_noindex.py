#!/usr/bin/env python3
"""Checks public/_headers: Markdown and the llms text files are noindex; HTML is not.

Usage:
    python3 scripts/check_noindex.py [--root public]
    python3 scripts/check_noindex.py --self-test

Workers static assets read public/_headers and never serve it. A request inherits every
matching rule. Rules run in UTF-8 byte order of the pattern, not file order. The same
header from several rules is joined with a comma. Within one rule every `! Header-Name`
detach runs before any assignment, so a detach removes that header only when an earlier
pattern set it. `*` matches any characters, including `/` (and the empty span). `:name`
matches one or more non-slash characters. The whole path must match.

The rules:

- every public/**/*.md, plus llms.txt and llms-full.txt, is served with X-Robots-Tag
  containing noindex (issue #483). The twins stay crawlable; search engines must not
  index them.
- no HTML page is served with X-Robots-Tag containing noindex or none, at the URL it is
  served at (x/index.html -> /x/, foo.html -> /foo) or at its literal file path.
- _headers has at most 100 rules, and no line longer than 2000 characters. Cloudflare
  ignores rules past 100.

`--self-test` copies public/, requires that copy to pass, then plants one break of each
kind and fails unless that break's own rule reports it. The detach plant edits
/product-facts.md, which is earlier in the file than /*.md; only UTF-8 order lets that
detach remove the splat's noindex. A later `X-Robots-Tag: nofollow` on one twin must
still leave noindex in place, because matching rules join rather than replace.
"""
import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADERS = "_headers"
MAX_RULES = 100
MAX_LINE = 2000
ROBOTS = "x-robots-tag"
NEEDED_TEXT = ("llms.txt", "llms-full.txt")


class Rule:
    def __init__(self, pattern):
        self.pattern = pattern
        self.detaches = []
        self.sets = []
        self.regex = None


def classify(raw):
    if not raw.strip() or raw.lstrip().startswith("#"):
        return "skip", ""
    if raw[:1].isspace():
        return "header", raw.strip()
    return "path", raw.strip()


def parse_header(body):
    if body.startswith("! "):
        name = body[2:].strip()
        return ("detach", name) if name else ("bad", body)
    name, sep, value = body.partition(":")
    if sep and name.strip():
        return ("set", name.strip(), value.strip())
    return ("bad", body)


def add_header(rule, body, number, problems):
    parsed = parse_header(body)
    if parsed[0] == "detach":
        rule.detaches.append(parsed[1])
    elif parsed[0] == "set":
        rule.sets.append((parsed[1], parsed[2]))
    else:
        problems.append(f"line {number}: not a header (`Name: value` or `! Name`)")


def parse_blocks(text):
    blocks = []
    problems = []
    current = None
    for number, raw in enumerate(text.splitlines(), 1):
        kind, body = classify(raw)
        if kind == "skip":
            continue
        if kind == "path":
            current = Rule(body)
            blocks.append(current)
            continue
        if current is None:
            problems.append(f"line {number}: header before any rule")
            continue
        add_header(current, body, number, problems)
    return blocks, problems


def merge_rules(blocks):
    by_pattern = {}
    order = []
    for block in blocks:
        rule = by_pattern.get(block.pattern)
        if rule is None:
            rule = Rule(block.pattern)
            by_pattern[block.pattern] = rule
            order.append(rule)
        rule.detaches.extend(block.detaches)
        rule.sets.extend(block.sets)
    return order


def starts_placeholder(pattern, index):
    if pattern[index] != ":":
        return False
    return index + 1 < len(pattern) and pattern[index + 1].isalpha()


def placeholder_end(pattern, index):
    end = index + 2
    while end < len(pattern) and (pattern[end].isalnum() or pattern[end] == "_"):
        end += 1
    return end


def next_piece(pattern, index):
    if pattern[index] == "*":
        return ".*", index + 1
    if starts_placeholder(pattern, index):
        return "[^/]+", placeholder_end(pattern, index)
    return re.escape(pattern[index]), index + 1


def pattern_body(pattern):
    pieces = []
    index = 0
    while index < len(pattern):
        piece, index = next_piece(pattern, index)
        pieces.append(piece)
    return "".join(pieces)


def compile_rules(blocks):
    rules = merge_rules(blocks)
    for rule in rules:
        rule.regex = re.compile(pattern_body(rule.pattern))
    return rules


def headers_for(path, rules):
    matched = [rule for rule in rules if rule.regex.fullmatch(path)]
    matched.sort(key=lambda rule: rule.pattern.encode("utf-8"))
    headers = {}
    for rule in matched:
        for name in rule.detaches:
            headers.pop(name.lower(), None)
        for name, value in rule.sets:
            key = name.lower()
            previous = headers.get(key)
            headers[key] = value if previous is None else previous + ", " + value
    return headers


def robots_tag(path, rules):
    return headers_for(path, rules).get(ROBOTS, "")


def literal_url(rel):
    return "/" + rel.as_posix()


def pretty_html_url(posix):
    if posix == "index.html":
        return "/"
    if posix.endswith("/index.html"):
        return "/" + posix[: -len("index.html")]
    return "/" + posix[: -len(".html")]


def line_problems(text):
    problems = []
    for number, line in enumerate(text.splitlines(), 1):
        if len(line) > MAX_LINE:
            problems.append(f"line {number}: longer than {MAX_LINE} characters ({len(line)})")
    return problems


def rule_count_problem(blocks):
    if len(blocks) > MAX_RULES:
        return [f"{len(blocks)} header rules, at most {MAX_RULES}"]
    return []


def require_noindex(url, rules):
    if "noindex" in robots_tag(url, rules).lower():
        return []
    return [f"{url}: missing noindex"]


def markdown_urls(root):
    return [literal_url(path.relative_to(root)) for path in sorted(root.rglob("*.md")) if path.is_file()]


def markdown_problems(root, rules):
    problems = []
    for url in markdown_urls(root):
        problems += require_noindex(url, rules)
    return problems


def text_file_problems(root, rules):
    problems = []
    for name in NEEDED_TEXT:
        found = [path for path in sorted(root.rglob(name)) if path.is_file()]
        if not found:
            problems.append(f"/{name}: missing file")
            continue
        for path in found:
            problems += require_noindex(literal_url(path.relative_to(root)), rules)
    return problems


def forbidden_on_html(url, rules):
    value = robots_tag(url, rules).lower()
    return [f"HTML page {url}: X-Robots-Tag contains {token}" for token in ("noindex", "none") if token in value]


def html_problems(root, rules):
    problems = []
    for path in sorted(root.rglob("*.html")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        for url in (literal_url(rel), pretty_html_url(rel.as_posix())):
            problems += forbidden_on_html(url, rules)
    return problems


def check(root):
    file = root / HEADERS
    if not file.is_file():
        return [f"no {HEADERS} under {root}"]
    text = file.read_text(encoding="utf-8")
    blocks, problems = parse_blocks(text)
    problems = line_problems(text) + problems + rule_count_problem(blocks)
    rules = compile_rules(blocks)
    problems += markdown_problems(root, rules)
    problems += text_file_problems(root, rules)
    problems += html_problems(root, rules)
    return problems


def is_path_line(line):
    if not line.strip() or line.lstrip().startswith("#"):
        return False
    return not line[:1].isspace()


def path_index(lines, path):
    for index, line in enumerate(lines):
        if is_path_line(line) and line.strip() == path:
            return index
    raise SystemExit(f"self-test: no rule {path}")


def find_block(lines, path):
    start = path_index(lines, path)
    end = start + 1
    while end < len(lines) and not is_path_line(lines[end]) and not lines[end].lstrip().startswith("#"):
        end += 1
    return start, end


def header_lines(text):
    return text.splitlines(keepends=True)


def without_rule(text, path):
    lines = header_lines(text)
    start, end = find_block(lines, path)
    del lines[start:end]
    return "".join(lines)


def without_header(text, path, name):
    lines = header_lines(text)
    start, end = find_block(lines, path)
    for index in range(start + 1, end):
        parsed = parse_header(lines[index].strip())
        if parsed[0] == "set" and parsed[1].lower() == name.lower():
            del lines[index]
            return "".join(lines)
    raise SystemExit(f"self-test: {path} has no {name}")


def with_header(text, path, header):
    lines = header_lines(text)
    start, _end = find_block(lines, path)
    lines.insert(start + 1, header if header.endswith("\n") else header + "\n")
    return "".join(lines)


def with_extra_rules(text):
    blocks, _problems = parse_blocks(text)
    extra = MAX_RULES - len(blocks) + 1
    suffix = "" if text.endswith("\n") else "\n"
    added = "".join(f"/zz-noindex-extra-{i}\n  X-Content-Type-Options: nosniff\n" for i in range(extra))
    return text + suffix + added


def with_long_line(text):
    suffix = "" if text.endswith("\n") else "\n"
    return text + suffix + ("#" + "x" * MAX_LINE) + "\n"


def with_html_literal(text):
    suffix = "" if text.endswith("\n") else "\n"
    return text + suffix + "/*.html\n  X-Robots-Tag: noindex\n"


def plant_splat(text):
    return without_rule(text, "/*.md")


def plant_llms(text):
    return without_header(text, "/llms.txt", "X-Robots-Tag")


def plant_llms_full(text):
    return without_header(text, "/llms-full.txt", "X-Robots-Tag")


def plant_star(text):
    return with_header(text, "/*", "  X-Robots-Tag: noindex")


def plant_none(text):
    return with_header(text, "/*", "  X-Robots-Tag: none")


def plant_detach(text):
    return with_header(text, "/product-facts.md", "  ! X-Robots-Tag")


def plant_join(text):
    return with_header(text, "/support/index.md", "  X-Robots-Tag: nofollow")


# (what is planted, how, the words that plant's own rule prints). A neighbour firing
# does not count: the words have to come from the rule for this break.
PLANTS = [
    ("the /*.md rule removed", plant_splat, "/zh-hant/support/index.md: missing noindex"),
    ("noindex removed from /llms.txt", plant_llms, "/llms.txt: missing noindex"),
    ("noindex removed from /llms-full.txt", plant_llms_full, "/llms-full.txt: missing noindex"),
    ("noindex added to /*", plant_star, "HTML page /privacy/: X-Robots-Tag contains noindex"),
    ("none added to /*", plant_none, "HTML page /privacy/: X-Robots-Tag contains none"),
    ("noindex added on the literal HTML path", with_html_literal, "HTML page /privacy/index.html: X-Robots-Tag contains noindex"),
    ("more than 100 rules", with_extra_rules, "header rules, at most 100"),
    ("a line longer than 2000 characters", with_long_line, "longer than 2000"),
    ("X-Robots-Tag detached for /product-facts.md", plant_detach, "/product-facts.md: missing noindex"),
]


def require_words(problems, words, what):
    if any(words in problem for problem in problems):
        return 0
    shown = problems[:8]
    print(f"self-test: planted {what}; wanted {words!r}, got {shown}")
    return 1


def write_headers(root, text):
    (root / HEADERS).write_text(text, encoding="utf-8")


def self_test(root):
    failures = 0
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch) / "site"
        shutil.copytree(root, copy)
        original = (copy / HEADERS).read_text(encoding="utf-8")
        clean = check(copy)
        if clean:
            failures += 1
            print(f"self-test: the unbroken copy doesn't pass: {clean[:8]}")
        write_headers(copy, plant_join(original))
        joined = check(copy)
        if joined:
            failures += 1
            print(f"self-test: a later X-Robots-Tag must join, not replace noindex: {joined[:8]}")
        for what, mutate, words in PLANTS:
            write_headers(copy, mutate(original))
            failures += require_words(check(copy), words, what)
    print(f"self-test: 1 clean copy, 1 join fixture, {len(PLANTS)} plants, {failures} failures")
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(ROOT / "public"))
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    root = Path(args.root)
    if args.self_test:
        return self_test(root)
    problems = check(root)
    for problem in problems:
        print(f"check_noindex: {problem}")
    md = len(markdown_urls(root))
    html = len([path for path in root.rglob("*.html") if path.is_file()])
    print(f"_headers noindex checked: {md} markdown, llms.txt, llms-full.txt, {html} HTML pages, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
