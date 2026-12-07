"""Read the approved draft and link placements directly from source.md."""
import re
from pathlib import Path


SLUG = "too-many-markdown-files"


def table_cells(row: str) -> list:
    return [cell.strip() for cell in row.strip("|").split("|")]


def load() -> tuple:
    source = Path(__file__).with_name("source.md").read_text(encoding="utf-8")
    sections = dict(re.findall(r"^## ([^\n]+)\n\n(.*?)(?=^## |\Z)", source, re.M | re.S))
    links = next(body for title, body in sections.items() if title.startswith("連回新頁"))
    table = [table_cells(row) for row in links.splitlines() if row.startswith("|")]
    _, _, append_row, before_features_row = table
    pages = {}
    backlinks = {}
    for column, draft_locale in enumerate(("en", "zh-Hant"), start=1):
        locale = draft_locale.lower()
        metadata, body = sections[f"{draft_locale} 稿"].rstrip().removesuffix("\n\n---").split("\n\n", 1)
        fields = dict(table_cells(row) for row in metadata.splitlines()[2:])
        llms, = re.findall(rf"^- {draft_locale}：`(.+)`$", links, re.M)
        label = llms[1:llms.index("](")]
        pages[locale] = {
            "title": fields["title"], "description": fields["description"], "h1": fields["H1"],
            "body": body, "label": label, "llms": "- " + llms,
        }
        backlinks[locale] = [
            (slug, row[column], before_features)
            for row, before_features in ((append_row, False), (before_features_row, True))
            for slug in re.findall(r"`/([^/]+)/`", row[0])
        ]
    return pages, backlinks


PAGES, BACKLINKS = load()
