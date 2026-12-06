"""Verify the five pinned #445 comments and generate the feature-page data."""
import argparse
import hashlib
import json
from pathlib import Path
from pprint import pformat
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = "redtear1115/mars-dawn-website"
IDS = dict(aria_final=7451905808, en_zhhant_body=7451100803, en_zhhant_fix=7451117556,
           daphne_alias=7450960182, ray_ok=7451420783)
SIX = ("zh-hans", "ja", "ko", "de", "fr", "es")
SHOTS = ("S1", "S2", "F1", "F2", "F3")


def fetch(pins, directory):
    assert {name: pin["id"] for name, pin in pins.items()} == IDS
    bodies = {}
    for name, pin in pins.items():
        id_ = pin["id"]
        raw = ((directory / f"{id_}.json").read_bytes() if directory else subprocess.check_output(
            ["gh", "api", "--method", "GET", f"repos/{REPO}/issues/comments/{id_}"]))
        comment = json.loads(raw)
        body = comment["body"]
        assert comment["id"] == id_ and pin["issue"] == 445, name
        assert comment["issue_url"] == f"https://api.github.com/repos/{REPO}/issues/445", name
        assert comment["updated_at"] == pin["updated_at"], f"{name}: updated_at changed"
        assert hashlib.sha256(body.encode()).hexdigest() == pin["sha256"], f"{name}: body changed"
        assert len(body) == pin["chars"] and comment["user"]["login"] == pin["author"], name
        assert comment["created_at"] == pin["created_at"], name
        bodies[name] = body
    assert '"445 ok"' in bodies["ray_ok"]
    return bodies


def section(body, heading):
    return ("\n" + body).split(f"\n{heading}\n", 1)[1].split("\n## ", 1)[0]


def rows(body):
    # Remove the single ASCII padding space on either side of each cell.
    return [line[2:-2].split(" | ") for line in body.splitlines() if line.startswith("| ")][1:]


def paths(text):
    return re.findall(r"`(/[^ `]+/)`", text)


def blocks(text):
    return re.findall(r"(?ms)^````markdown\n(.*?)^````$", text)


def llms(text):
    return ["- " + line[3:-1] for line in text.splitlines() if line.startswith("- `[")]


def parse(b):
    final, original, fix = (b[key] for key in ("aria_final", "en_zhhant_body", "en_zhhant_fix"))
    hrefs = dict(zip(*[iter(paths(section(fix, "## href")))] * 2))
    slugs = tuple(path.strip("/") for path in hrefs.values() if path.count("/") == 2)
    assert len(hrefs) == 4 and len(slugs) == 2
    aliases = {}
    for _, canonical, alias, _ in rows(section(b["daphne_alias"], "## 結論")):
        aliases.update((path, paths(canonical)[0]) for path in paths(alias))
    assert len(aliases) == 3
    pages = {}
    approved_llms = llms(section(final, "## en／zh-Hant 的 llms 網址"))
    assert len(approved_llms) == 4
    bodies = blocks(original)
    meta = rows(section(fix, "## title／description"))
    assert len(bodies) == 4 and len(meta) == 2
    for i, slug in enumerate(slugs):
        for j, locale in enumerate(("en", "zh-hant")):
            body = bodies[2*i + 1-j]
            for old, new in sorted(hrefs.items(), key=lambda pair: -len(pair[0])):
                body = body.replace(old, new)
            assert all(old not in body for old in hrefs)
            title, description = meta[i][1+2*j:3+2*j]
            pages[locale, slug] = dict(title=title, description=description, body=body,
                                       llms=approved_llms[2*j+i])
    alternates = {}
    alt_rows = rows(section(original, "## alt（提案）"))
    for j, locale in enumerate(("en", "zh-hant")):
        alternates[locale] = {row[0]: row[j+1] for row in alt_rows if row[0] in SHOTS}
    for locale, heading in zip(SIX, ("zh-Hans", *SIX[1:])):
        content = re.split(r"(?m)^## (?:zh-Hans|ja|ko|de|fr|es|沒寫進六語)$",
                           final.split(f"\n## {heading}\n", 1)[1], maxsplit=1)[0]
        titles = re.findall(r"(?m)^title：`(.*?)`$", content)
        descriptions = re.findall(r"(?m)^description：`(.*?)`$", content)
        for slug, title, description, body, line in zip(
                slugs, titles, descriptions, blocks(content), llms(content)):
            pages[locale, slug] = dict(title=title, description=description, body=body, llms=line)
        alternates[locale] = {row[0]: row[1] for row in rows(content) if row[0] in SHOTS}
    for (locale, slug), page in pages.items():
        page["alt"] = {id_: alternates[locale][id_] for id_ in
                       (SHOTS[:2] if slug == slugs[0] else SHOTS[2:])}
        path = "/" if locale == "en" else f"/{locale}/"
        assert f"](https://marsdawn.southern-light.dev{path}{slug}/index.md)" in page["llms"], (locale, slug, page["llms"])
    menu_blocks = re.findall(r"```text\n(.*?)\n```", section(final, "## 選單原句"), re.S)
    menus = {locale: dict(line.split(" = ", 1) for line in block.splitlines())
             for locale, block in zip(SIX, menu_blocks)}
    cards, edits = section(final, "## 八語互連").split("### 既有頁", 1)
    cards = [(locale.lower(), title, text, paths(href)[0]) for locale, title, text, href in rows(cards)]
    source_cards = section(original, next(line for line in original.splitlines()
                                          if line.startswith("## ") and "入口卡" in line))
    assert cards == [(locale.lower(), title, text, hrefs[paths(href)[0]])
                     for locale, title, text, href in rows(source_cards)]
    changes = {}
    for i, (target, instruction) in enumerate(rows(edits)):
        locale = "zh-hant" if target.startswith("`/zh-hant/") else "en"
        if i < 4 or i >= 8:
            sentences = instruction.split("：", 1) if locale == "zh-hant" or i < 4 else instruction.split(": ", 1)
            text = sentences[1].removesuffix("不改現有導言。").removesuffix(" Do not edit the current intro.")
        elif i < 6:
            phrase = re.search(r"「([^」]+)」" if locale == "zh-hant" else r'"([^"]+)"', instruction)[1]
            text = f"[{phrase}]({paths(instruction)[0]})"
        else:
            text = re.search(r"\[[^\]]+\]\(/[^)]+\)", instruction)[0]
        changes.setdefault(locale, []).append(text)
    assert len(pages) == 16 and all(len(items) == 5 for items in changes.values())
    return dict(SLUGS=slugs, PAGES=pages, ALIASES=aliases, CARDS=cards, EDITS=changes, MENUS=menus)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-dir", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    bundle = parse(fetch(json.loads((HERE / "sources.json").read_bytes()), args.from_dir))
    output = ('"""Generated by scripts/copy445/ingest.py. Do not edit by hand."""\n\n' +
              "\n\n".join(f"{key} = {pformat(value, sort_dicts=False, width=110)}"
                          for key, value in bundle.items()) + "\n").encode()
    destination = HERE / "data.py"
    if args.check:
        assert destination.read_bytes() == output, "data.py differs from pinned sources"
    else:
        destination.write_bytes(output)
    print(f"OK: five pinned comments, {len(bundle['PAGES'])} pages")


if __name__ == "__main__":
    main()
