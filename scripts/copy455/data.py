"""Read the approved legacy codebase drafts and backlinks from their source slices."""
import re
from pathlib import Path
from textwrap import dedent


SLUG = "understand-legacy-codebase"
FENCE = re.compile(r"^(?P<indent> {0,3})(?P<ticks>`{3,})(?P<info>[^`\n]*)\n", re.M)
FIGURE = re.compile(r"(?:【(?:圖|图|図|그림)|\[(?:Figure|Abbildung|Figura))[ :\u00a0：].*?alt\u00a0?[:：](?P<alt>.+)[】\]]")


def chunks(source: str):
    """Yield (source text, code or None), matching the opening fence's width."""
    position = 0
    while opening := FENCE.search(source, position):
        closing = re.compile(rf"^ {{0,3}}`{{{len(opening['ticks'])},}} *$", re.M).search(source, opening.end())
        assert closing, "unclosed copy fence"
        yield source[position:opening.start()], None
        code = source[opening.end():closing.start()].removesuffix("\n")
        if opening["indent"]:
            code = dedent(code)
        yield source[opening.start():closing.end()], code
        position = closing.end()
    yield source[position:], None


def read_sections(filename: str) -> dict:
    source = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    headings = []
    offset = 0
    for text, code in chunks(source):
        if code is None:
            headings.extend((match[1], offset + match.start(), offset + match.end())
                            for match in re.finditer(r"^## (.+)\n\n", text, re.M))
        offset += len(text)
    return {
        title: source[end:headings[index + 1][1] if index + 1 < len(headings) else len(source)]
        for index, (title, _, end) in enumerate(headings)
    }


def table_rows(section: str) -> list:
    return [[cell.strip(" ") for cell in row.strip("|").split("|")]
            for row in section.splitlines() if row.startswith("|")][2:]


def page_copy(draft: str, llms: str) -> dict:
    metadata, body = draft.split("\n\n", 1)
    fields = dict(table_rows(metadata))
    return {
        "title": fields["title"], "description": fields["description"], "h1": fields["H1"],
        "body": body, "llms": llms, "label": llms[3:llms.index("](")],
    }


def llms_line(section: str, locale: str) -> str:
    prefix = "" if locale == "en" else f"{locale}/"
    line, = re.findall(rf"^- \[.+\]\(https://[^/]+/{prefix}{SLUG}/index\.md\): .+$", section, re.M)
    return line


def load() -> tuple:
    sections = read_sections("source.md")
    links = sections["連回新頁（en／zh-Hant 才加）"]
    pages = {}
    backlinks = {}
    for column, draft_locale in enumerate(("en", "zh-Hant"), start=2):
        locale = draft_locale.lower()
        pages[locale] = page_copy(sections[f"{draft_locale} 稿"].rstrip("\n"), llms_line(links, locale))
        backlinks[locale] = {row[0].strip("`/"): row[column] for row in table_rows(links)}

    sections = read_sections("source-6lang.md")
    links = sections["回連新頁（6 語）"]
    tables = {
        slug: dict(table_rows(table))
        for slug, table in re.findall(r"^\*\*`/([^\n]+?)/`\*\*[^\n]+\n\n((?:\|[^\n]+\n)+)", links, re.M)
    }
    for draft_locale in ("zh-Hans", "ja", "ko", "de", "fr", "es"):
        locale = draft_locale.lower()
        draft, = re.findall(r"^<details>[^\n]+\n\n(.*?)\n\n</details>$", sections[draft_locale], re.M | re.S)
        pages[locale] = page_copy(draft, llms_line(sections["llms.txt（另加 sitemap）"], locale))
        backlinks[locale] = {slug: rows[draft_locale] for slug, rows in tables.items()}
    assert len(backlinks["en"]) == 5
    assert all(links.keys() == backlinks["en"].keys() for links in backlinks.values())
    return pages, backlinks


PAGES, BACKLINKS = load()
