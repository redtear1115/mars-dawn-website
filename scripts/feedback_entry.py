"""Home and /features/ feedback-offer entry (website #444).

Shown only for en and zh-hant. The campaign ends 2027-01-10. To remove it:
delete this module, delete the two call sites in build_pages.py, and delete
the .feedback-offer rules in public/assets/site.css. Do not put the end date
in page text.
"""
from xml.sax.saxutils import escape as xml_escape

# Public copy is approved issuecomment-7914090760 option A. Do not edit it.
COPY = {
    "en": (
        "Have MarsDawn on your Mac? Two short answers for an offer code to unlock it.",
        "Open the form",
        "https://events.kindoflab.com/offer/marsdawn-feedback",
    ),
    "zh-hant": (
        "Mac 上裝了 MarsDawn？兩個短答，換一組一次性解鎖的兌換碼。",
        "填寫表單",
        "https://events.kindoflab.com/zh-hant/offer/marsdawn-feedback",
    ),
}


def html(locale: str) -> str:
    """The notice, or "" for every locale that is not en or zh-hant."""
    row = COPY.get(locale)
    if row is None:
        return ""
    text, label, url = row
    return (
        '<aside class="feedback-offer" data-feedback-offer>\n'
        f"<p>{xml_escape(text)}</p>\n"
        f'<p><a href="{xml_escape(url)}">{xml_escape(label)}</a></p>\n'
        "</aside>"
    )


def insert_after_intro(locale: str, intro: str) -> str:
    """Put the notice after the features intro section, before the feature cards."""
    block = html(locale)
    if not block:
        return intro
    marker = "</section>"
    at = intro.find(marker)
    assert at != -1, "features intro has no section"
    at += len(marker)
    return intro[:at] + "\n" + block + intro[at:]
