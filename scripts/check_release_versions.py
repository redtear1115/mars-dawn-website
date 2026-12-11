#!/usr/bin/env python3
"""Check the pieces intro in every built homepage and Markdown twin."""

import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

import release_versions  # noqa: E402
from promo130.data import DATA  # noqa: E402

PUBLIC = Path(__file__).resolve().parent.parent / "public"
LOCALES = ("en", "zh-hant", "zh-hans", "ja", "de", "fr", "es", "ko")
EXPECTED = [release_versions.MAC_APP, release_versions.MARSDAWN_CLI, release_versions.MARSDAWN_MCP]


def check_page(locale: str, path: Path, page: str) -> None:
    where = f"{locale} ({path.relative_to(PUBLIC.parent)})"
    if path.suffix == ".html":
        section = re.search(r'<section class="pieces">(.*?)</section>', page, re.DOTALL)
        intro = re.search(r"<p>(.*?)</p>", section[1], re.DOTALL) if section else None
    else:
        heading = re.escape(DATA["pieces"][locale]["h"])
        intro = re.search(rf"^## {heading}\n(?:[ \t]*\n)*([^\n]+)", page, re.MULTILINE)
    if not intro:
        raise ValueError(f"{where}: missing pieces intro")
    versions = re.findall(r"\d+(?:\.\d+){2,}", intro[1])
    if versions != EXPECTED:
        raise ValueError(f"{where}: expected pieces intro versions {EXPECTED}, found {versions}")


def self_test() -> None:
    locale = "zh-hant"
    path = PUBLIC / locale / "index.html"
    page = path.read_text(encoding="utf-8")
    check_page(locale, path, page)
    before, section, after = page.partition('<section class="pieces">')
    wrong_version = "999" + release_versions.MARSDAWN_CLI
    broken = before + section + after.replace(
        f"marsdawn {release_versions.MARSDAWN_CLI}", f"marsdawn {wrong_version}", 1
    )
    try:
        check_page(locale, path, broken)
    except ValueError as error:
        if str(error).startswith("zh-hant (public/zh-hant/index.html):") and wrong_version in str(error):
            print("Release versions self-test passed.")
            return
        raise
    raise ValueError("zh-hant (public/zh-hant/index.html): self-test accepted a wrong CLI version")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        for locale in LOCALES:
            folder = PUBLIC if locale == "en" else PUBLIC / locale
            for filename in ("index.html", "index.md"):
                path = folder / filename
                try:
                    page = path.read_text(encoding="utf-8")
                except (OSError, UnicodeError) as error:
                    raise ValueError(f"{locale} ({path.relative_to(PUBLIC.parent)}): {error}") from error
                check_page(locale, path, page)
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print("Release versions match in all homepage intros and Markdown twins.")


if __name__ == "__main__":
    main()
