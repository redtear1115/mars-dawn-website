"""Approved Japanese copy for the Markdown viewer comparison (#465)."""

from pathlib import Path

from rich_pages import md_blocks, md_inline

TITLE = "Mac の Markdown（.md）ビューアおすすめ8選：無料・有料で比較【2026年】"
DESCRIPTION = "生成AIが書いた .md や README を Mac でサクッと確認したい人へ。Markdown ビューア8本を無料と有料（買い切り・サブスク）に分けて、価格、クイックルック、Mermaid、PDF などで比較しました。"
LINK_TEXT = "Mac向けMarkdownビューアのおすすめ8選（2026年）"

COLUMN_KEYS = ("price", "quick-look", "mermaid", "math", "pdf", "live-reload", "build")
FREE_APPS = ("macdown-3000", "markedit", "obsidian", "qlmarkdown", "vs-code")
PAID_APPS = ("marked", "marsdawn", "typora")


def _heading(markdown: str, level: int, anchor: str = "") -> tuple[str, str]:
    heading, _, rest = markdown.partition("\n\n")
    attr = f' id="{anchor}"' if anchor else ""
    return f"<h{level}{attr}>{md_inline(heading)}</h{level}>", rest


def _app_group(markdown: str, slugs: tuple) -> str:
    group, *apps = markdown.split("\n### ")
    heading, _ = _heading(group, 2)
    parts = [heading]
    assert len(apps) == len(slugs)
    for app, slug in zip(apps, slugs):
        heading, body = _heading(app, 3, slug)
        parts.extend((heading, md_blocks(body)))
    return "\n".join(parts)


def _table(markdown: str, slugs: tuple, table_html, anchor: str, header_ids: bool) -> str:
    heading, table = _heading(markdown, 3, anchor)
    head, _, *rows = [
        [md_inline(cell.strip(" ")) for cell in line[1:-1].split("|")]
        for line in table.strip().splitlines()
    ]
    data = {"head": head, "rows": rows, "cols": COLUMN_KEYS, "apps": [{"slug": slug} for slug in slugs]}
    return heading + "\n" + table_html(data, label_id=anchor, header_ids=header_ids)


def page(table_html) -> dict:
    markdown = Path(__file__).with_name("approved.md").read_text(encoding="utf-8")
    intro, quicklook, comparison, free, paid, agents, not_for, faq = markdown[2:].split("\n## ")
    h1, lead = _heading(intro, 1)
    intro_html = f'<section class="intro">\n  {h1}\n  {md_blocks(lead)}\n</section>'

    comparison, free_table, paid_table = comparison.split("\n### ")
    cmp_h, _ = _heading(comparison, 2, "comparison")
    paid_table, note = paid_table.strip().rsplit("\n\n", 1)

    faq, download = faq.strip().rsplit("\n\n", 1)
    faq_head, *questions = faq.split("\n### ")
    faq_h, _ = _heading(faq_head, 2, "faq")
    faq_parts = ['<section class="faq">', faq_h]
    for question in questions:
        heading, answer = _heading(question, 3)
        faq_parts.extend((heading, md_blocks(answer)))
    faq_parts[-1] = faq_parts[-1].replace("<p>", '<p><span id="col-cli-line"></span>', 1)
    faq_parts.append("</section>")

    quicklook_h, quicklook_body = _heading(quicklook, 2)
    agents_h, agents_body = _heading(agents, 2)
    not_for_h, not_for_body = _heading(not_for, 2, "not-for")
    body = "\n".join([
        intro_html, quicklook_h, md_blocks(quicklook_body), cmp_h,
        _table(free_table, FREE_APPS, table_html, "comparison-free", True),
        "<!-- TODO(#451): Japanese yen price still shows the old amount; waiting for the new JPY price -->",
        _table(paid_table, PAID_APPS, table_html, "comparison-paid", False),
        md_blocks(note), _app_group(free, FREE_APPS), _app_group(paid, PAID_APPS),
        agents_h, md_blocks(agents_body), not_for_h, md_blocks(not_for_body),
        *faq_parts, md_blocks(download),
    ])
    return {"title": TITLE, "description": DESCRIPTION, "body": body}
