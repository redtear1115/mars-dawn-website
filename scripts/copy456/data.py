"""Parse the approved math preview page drafts and backlinks."""
import re
from pathlib import Path

from copy455.data import FIGURE, chunks, table_rows


SLUG = "markdown-math-preview-mac"
LOCALES = ("en", "zh-Hant", "zh-Hans", "ja", "ko", "de", "fr", "es")


def read_sections(filename: str) -> dict:
    sections = {}
    current = None
    source = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    heading = re.compile(r"^## (.+)\n\n", re.M)
    for text, code in chunks(source):
        if code is not None:
            if current is not None:
                sections[current] += text
            continue
        start = 0
        for match in heading.finditer(text):
            if current is not None:
                sections[current] += text[start:match.start()]
            current = match[1]
            sections[current] = ""
            start = match.end()
        if current is not None:
            sections[current] += text[start:]
    return sections


def page_copy(draft: str, llms: str) -> dict:
    metadata, body = draft.split("\n\n", 1)
    opening, *fields, closing = metadata.split("\n")
    assert (opening, closing) == ("```text", "```")
    values = dict(field.split(": ", 1) for field in fields)
    return {
        "title": values["title"], "description": values["description"], "h1": values["H1"],
        "body": body, "llms": llms, "label": llms[3:llms.index("](")],
    }


def load() -> tuple:
    primary = read_sections("source.md")
    translated = read_sections("source-6lang.md")
    links = primary["回連到新頁（en／zh-Hant 才加）"]
    tables = {
        slug: dict(table_rows(table))
        for slug, table in re.findall(
            r"^\*\*`/([^\n]+?)/`\*\*[^\n]+\n\n((?:\|[^\n]+\n)+)",
            translated["回連新頁（6 語）"], re.M,
        )
    }
    pages = {}
    backlinks = {}
    for name in LOCALES:
        locale = name.lower()
        if name in ("en", "zh-Hant"):
            column = 2 if name == "en" else 3
            draft = primary[f"{name} 稿"].rstrip("\n")
            backlinks[locale] = {row[0].strip("`/"): row[column] for row in table_rows(links)}
            llms_section = links
        else:
            draft, = re.findall(r"^<details>[^\n]+\n\n(.*?)\n\n</details>$", translated[name], re.M | re.S)
            backlinks[locale] = {slug: rows[name] for slug, rows in tables.items()}
            llms_section = translated["llms.txt（另加 sitemap）"]
        prefix = "" if locale == "en" else f"{locale}/"
        llms, = re.findall(rf"^- \[.+\]\(https://[^/]+/{prefix}{SLUG}/index\.md\): .+$", llms_section, re.M)
        pages[locale] = page_copy(draft, llms)
    assert len(backlinks["en"]) == 5
    assert all(links.keys() == backlinks["en"].keys() for links in backlinks.values())
    return pages, backlinks


PAGES, BACKLINKS = load()
