#!/usr/bin/env python3
# SPDX-License-Identifier: MIT (see tools/LICENSE)
"""Check that the English and German guides match in structure and facts.

Usage:  python3 tools/check_parity.py

For every Markdown file in en/ there must be a file with the same name in de/, and the reverse.
Each pair must have the same number of headings, bold labels, list items and table rows, and the
same numbers, web addresses and links to other guides. Wording may differ; structure and facts may not.
build_site.py runs this check before it builds the site.

Exit code: 0 if both languages match, 1 otherwise. Only the standard library is used.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Pages whose German address is not just the English one with /de/ for /en/. Maps German to English.
SAME_PAGE = {
    "https://www.wissenschaftliche-integritaet.de/de/kodex": "https://www.wissenschaftliche-integritaet.de/en/code",
}


def strip_code(text):
    """Remove fenced code blocks, which hold language-specific charts and examples."""
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def norm_url(url):
    """Treat language variants of one page as the same address (…/en/… and …/de/…)."""
    url = url.rstrip("/.,;:*_")
    url = SAME_PAGE.get(url, url)
    return re.sub(r"/(en|de|english|deutsch)(?=[/#]|$)", "/<lang>", url)


def norm_link(target):
    """The link to the same guide in the other language differs only in en/de."""
    return re.sub(r"(^|/)(en|de)/", r"\1<lang>/", target)


def profile(text):
    """Return the counts and facts that must be equal in both languages."""
    body = strip_code(text)
    no_urls = re.sub(r"https?://\S+", "", body)
    no_urls = re.sub(r"\]\([^)]*\)", "]", no_urls)
    # "4th" and "4." are the same number; ordinal endings are allowed after the digits.
    numbers = [n.replace(",", ".") for n in re.findall(r"(?<![\w.])\d+(?:[.,]\d+)?(?=(?:st|nd|rd|th)\b|(?!\w))", no_urls)]
    return {
        "headings": len(re.findall(r"^#+ ", body, re.M)),
        "bold labels": len(re.findall(r"^\*\*(?:\\\*|[^*\n])+\*\*", body, re.M)),
        "list items": len(re.findall(r"^\s*(?:[-*]|\d+\.) ", body, re.M)),
        "table rows": len(re.findall(r"^\|", body, re.M)),
        "numbers": Counter(numbers),
        "web addresses": Counter(norm_url(u) for u in re.findall(r"https?://[^\s)>\]]+", body)),
        "guide links": Counter(norm_link(t) for t in re.findall(r"\]\(((?!https?://)[^)\s]+)\)", body)),
    }


def describe(name, a, b):
    if isinstance(a, Counter):
        en_only, de_only = list((a - b).elements()), list((b - a).elements())
        return f"{name}: EN only {en_only[:6]}, DE only {de_only[:6]}"
    return f"{name}: EN {a}, DE {b}"


def check():
    """Return a list of problems; empty if both languages match."""
    problems = []
    for folder in ("en", "de"):
        other = "de" if folder == "en" else "en"
        for f in sorted((ROOT / folder).rglob("*.md")):
            rel = f.relative_to(ROOT / folder)
            if not (ROOT / other / rel).is_file():
                problems.append(f"{folder}/{rel}: no {other}/{rel}")
    for en in sorted((ROOT / "en").rglob("*.md")):
        rel = en.relative_to(ROOT / "en")
        de = ROOT / "de" / rel
        if not de.is_file():
            continue
        a = profile(en.read_text(encoding="utf-8"))
        b = profile(de.read_text(encoding="utf-8"))
        for key in a:
            if a[key] != b[key]:
                problems.append(f"{rel}: {describe(key, a[key], b[key])}")
    return problems


def main():
    problems = check()
    pairs = len(list((ROOT / "en").rglob("*.md")))
    if problems:
        print(f"EN/DE differ in {len(problems)} place(s):")
        print("\n".join("  " + p for p in problems))
        return 1
    print(f"EN/DE parity: {pairs} file pairs match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
