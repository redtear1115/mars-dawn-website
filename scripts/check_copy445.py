"""Check the built #445 pages and their approved copy without fetching comments."""
import argparse
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re

from build_pages import BASE_URL, LOCALES, UI, html_to_markdown, page_path
from copy445 import data
from copy454 import data as copy454_data
from copy455 import data as copy455_data

PUBLIC = Path(__file__).resolve().parents[1] / "public"
EXISTING = ("features", "reviewing-agent-plans", "copy-for-ai", "cli/skill")
REJECTED = ("再存檔時，同一視窗會告訴你", "之後的修改會出現在同一個視窗")
FIGURE = re.compile(r"<figure\b.*?</figure>\n?", re.S)


class PageTags(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def twin_body(locale, text):
    marker = f"\n\n## {UI[locale]['more']}\n\n"
    body, tail = text.rsplit(marker, 1)
    assert tail, "twin navigation is empty"
    return body + "\n"


def without_figures(markdown):
    return re.sub(r"(?m)^!\[.*\]\(https://[^\n]+\)\n\n", "", markdown)


def check_page(locale, slug, html, twin, lines, full):
    copy = data.PAGES[locale, slug]
    path = page_path(locale, slug)
    tags = PageTags(html).tags
    assert unescape(re.search(r"<title>(.*?)</title>", html)[1]) == copy["title"], f"{path}: title"
    assert [attrs["content"] for tag, attrs in tags
            if tag == "meta" and attrs.get("name") == "description"] == [copy["description"]], f"{path}: description"
    assert [attrs["href"] for tag, attrs in tags
            if tag == "link" and attrs.get("rel") == "canonical"] == [BASE_URL + path], f"{path}: canonical"
    assert not any(tag == "style" or "style" in attrs for tag, attrs in tags), f"{path}: inline style"
    main = html.split('<main id="main">', 1)[1].split("</main>", 1)[0]
    link, = (link for referrer, link, before_features in copy454_data.BACKLINKS[locale]
             if referrer == slug and before_features)
    anchor, = re.findall(rf"^- \[.*?\]\({page_path(locale, 'features')}\)$", copy["body"], re.M)
    inserted = f"- {link}\n"
    if slug == "claude-code-markdown-viewer":
        inserted += f"- {copy455_data.BACKLINKS[locale][slug]}\n"
    expected_body = copy["body"].replace(anchor, inserted + anchor, 1)
    rendered = html_to_markdown(FIGURE.sub("", main))
    assert rendered == expected_body, f"{path}: HTML body converted to Markdown differs"
    body = twin_body(locale, twin)
    assert without_figures(body) == expected_body, f"{path}: twin body differs"
    images = [attrs for tag, attrs in PageTags(main).tags if tag == "img"]
    assert [img["alt"] for img in images] == list(copy["alt"].values()), f"{path}: alts"
    capture = "zh-hant" if locale == "zh-hant" else "en"
    for (id_, alt), img in zip(copy["alt"].items(), images):
        src = img["src"]
        assert f"/feature-{id_.lower()}-{capture}-" in src, f"{path}: capture"
        assert f"![{alt}]({BASE_URL}{src})" in body, f"{path}: twin alt"
        candidates = [src] + [part.split()[0] for part in img.get("srcset", "").split(",") if part]
        assert all((PUBLIC / url.lstrip("/")).is_file() for url in candidates), f"{path}: missing image"
    assert lines.count(copy["llms"]) == 1, f"{path}: llms line"
    assert f"\nSource: {BASE_URL}{path}\n\n{body}" in full, f"{path}: llms-full body"
    assert not any(phrase in main for phrase in REJECTED), f"{path}: rejected copy"


def check_typography():
    def body(locale):
        return "\n".join(data.PAGES[locale, slug]["body"] for slug in data.SLUGS)

    french = body("fr")
    french_copy = french + "\n".join(
        item["title"] + item["description"] + item["llms"] + "".join(item["alt"].values())
        for (locale, _), item in data.PAGES.items() if locale == "fr")
    assert "«\u00a0Plan\u00a0»" in french
    assert "plan.md:42" in french_copy
    assert "\u2019" in french and not re.search(r"\w'\w", french_copy)
    assert not re.search(r"«[^\u00a0]|[^\u00a0]»|(?<!\u00a0)[:;!?]",
                         french_copy.replace("plan.md:42", "").replace("https://", ""))
    german = body("de")
    assert "\u2026" in german and "\u22ef" not in german
    assert not re.search(r"(?<!\u00a0)\u2026", german)
    assert "不用重新载入" in body("zh-hans")
    for locale, menu in data.MENUS.items():
        for key, label in menu.items():
            # The French and Spanish bodies only mention a window as a common noun.
            if key == "Window" and locale in ("fr", "es"):
                continue
            assert label in body(locale), f"{locale}: missing exact menu label {label!r}"


def check_site():
    lines = (PUBLIC / "llms.txt").read_text().splitlines()
    full = (PUBLIC / "llms-full.txt").read_text()
    sitemap = (PUBLIC / "sitemap.xml").read_text()
    redirects = (PUBLIC / "_redirects").read_text().splitlines()
    for locale, slug in data.PAGES:
        path = page_path(locale, slug)
        page = PUBLIC / path.strip("/")
        check_page(locale, slug, (page / "index.html").read_text(),
                   (page / "index.md").read_text(), lines, full)
        assert f"<loc>{BASE_URL}{path}</loc>" in sitemap, f"{path}: sitemap"
    for locale, definition in LOCALES.items():
        root = definition["root"].rstrip("/")
        for alias, canonical in data.ALIASES.items():
            assert redirects.count(f"{root}{alias} {root}{canonical} 301") == 1
            assert not (PUBLIC / (root + alias).strip("/")).exists()
            assert root + alias not in sitemap and root + alias not in full
            assert not any(root + alias in line for line in lines)
        for slug in EXISTING:
            path = page_path(locale, slug)
            page = PUBLIC / path.strip("/")
            for file in ("index.html", "index.md"):
                content = (page / file).read_text()
                assert not any(phrase in content for phrase in REJECTED), path
                if locale not in data.EDITS:
                    assert not any(new in content for new in data.SLUGS), path
        if locale in data.EDITS:
            expected = data.EDITS[locale]
            for slug, edits in zip(EXISTING, (expected[:2], expected[2:3], expected[3:4], expected[4:])):
                twin = (PUBLIC / page_path(locale, slug).strip("/") / "index.md").read_text()
                assert all(edit in twin for edit in edits), f"{locale}/{slug}: approved link text"
            twin = (PUBLIC / page_path(locale, "features").strip("/") / "index.md").read_text()
            for lang, label, text, href in data.CARDS:
                if lang == locale:
                    assert f"[{label}]({href})" in twin and text in twin, f"{locale}: feature card"
    check_typography()


def self_test():
    locale, slug = "fr", data.SLUGS[0]
    page = PUBLIC / page_path(locale, slug).strip("/")
    html, twin = ((page / name).read_text() for name in ("index.html", "index.md"))
    lines = (PUBLIC / "llms.txt").read_text().splitlines()
    full = (PUBLIC / "llms-full.txt").read_text()
    cases = [
        (html.replace("<title>", "<title>drift ", 1), twin, lines, full, "title"),
        (html.replace("L’ouvrir", "L'ouvrir", 1), twin, lines, full, "HTML body"),
        (html, twin.replace("L’ouvrir", "L'ouvrir", 1), lines, full, "twin body"),
        (html.replace(data.PAGES[locale, slug]["alt"]["S1"], "wrong", 1), twin, lines, full, "alts"),
        (html, twin, [], full, "llms line"),
        (html, twin, lines, "", "llms-full body"),
    ]
    for mutated_html, mutated_twin, mutated_lines, mutated_full, expected in cases:
        try:
            check_page(locale, slug, mutated_html, mutated_twin, mutated_lines, mutated_full)
        except AssertionError as error:
            assert expected in str(error), f"expected {expected!r}, got {error}"
        else:
            raise AssertionError(f"self-test missed {expected}")
    print(f"OK: {len(cases)} copy mutations caught")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    check_site()
    print("OK: 16 feature pages, exact HTML/twin/llms copy, 24 aliases, and scoped interlinks")
    if args.self_test:
        self_test()


if __name__ == "__main__":
    main()
