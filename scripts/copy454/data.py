"""Read the approved drafts and link placements directly from the Markdown sources."""
import re
from pathlib import Path


SLUG = "too-many-markdown-files"


def table_cells(row: str) -> list:
    return [cell.strip(" ") for cell in row.strip("|").split("|")]


def read_sections(filename: str) -> dict:
    source = Path(__file__).with_name(filename).read_text(encoding="utf-8")
    return dict(re.findall(r"^## ([^\n]+)\n\n(.*?)(?=^## |\Z)", source, re.M | re.S))


def page_copy(draft: str, llms: str) -> dict:
    metadata, body = draft.split("\n\n", 1)
    fields = dict(table_cells(row) for row in metadata.splitlines()[2:])
    return {
        "title": fields["title"], "description": fields["description"], "h1": fields["H1"],
        "body": body, "label": llms[1:llms.index("](")], "llms": "- " + llms,
    }


def load() -> tuple:
    sections = read_sections("source.md")
    links = next(body for title, body in sections.items() if title.startswith("連回新頁"))
    table = [table_cells(row) for row in links.splitlines() if row.startswith("|")]
    _, _, append_row, before_features_row = table
    pages = {}
    backlinks = {}
    for column, draft_locale in enumerate(("en", "zh-Hant"), start=1):
        locale = draft_locale.lower()
        draft = sections[f"{draft_locale} 稿"].rstrip("\n").removesuffix("\n\n---")
        llms, = re.findall(rf"^- {draft_locale}：`(.+)`$", links, re.M)
        pages[locale] = page_copy(draft, llms)
        backlinks[locale] = [
            (slug, row[column], before_features)
            for row, before_features in ((append_row, False), (before_features_row, True))
            for slug in re.findall(r"`/([^/]+)/`", row[0])
        ]
    sections = read_sections("source-6lang.md")
    links = next(body for title, body in sections.items() if title.startswith("回連新頁"))
    placements = []
    for before_features, match in enumerate(re.finditer(
        r"^\*\*[AB]\*\*([^\n]+)\n\n((?:\|[^\n]+\n)+)", links, re.M
    )):
        slugs = re.findall(r"`/([^/]+)/`", match[1])
        rows = dict(table_cells(row) for row in match[2].splitlines()[2:])
        placements.append((bool(before_features), slugs, rows))
    assert len(placements) == 2
    llms_section = next(body for title, body in sections.items() if title.startswith("llms.txt"))
    for draft_locale in ("zh-Hans", "ja", "ko", "de", "fr", "es"):
        locale = draft_locale.lower()
        draft, = re.findall(r"^<details>[^\n]+\n\n(.*?)\n\n</details>$",
                            sections[draft_locale], re.M | re.S)
        llms, = re.findall(rf"^\[.+\]\(https://[^/]+/{locale}/{SLUG}/index\.md\): .+$",
                           llms_section, re.M)
        pages[locale] = page_copy(draft, llms)
        backlinks[locale] = [
            (slug, rows[draft_locale].removesuffix(".") if (locale, slug) == ("ko", "reviewing-agent-plans")
             else rows[draft_locale], before_features)
            for before_features, slugs, rows in placements
            for slug in slugs
        ]
    return pages, backlinks


PAGES, BACKLINKS = load()
