#!/usr/bin/env python3
# SPDX-License-Identifier: MIT (see tools/LICENSE)
"""Build site/index.html: one bilingual page with every guide from en/ and de/,
and copy templates/ (same files in en/ and de/) to site/templates/.

Markdown is converted with pandoc (its markdown reader; the gfm reader of pandoc 2.9 crashes), links between .md files
become in-page routes such as #en-2-3, and everything is embedded in one HTML file.

    python3 tools/build_site.py
"""
import json
from html import unescape
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_parity  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "index.html"
TEMPLATES = ROOT / "templates"
TEMPLATE_URL = "https://benk3nobi.github.io/science-guides/templates/"


def route_of(path: Path) -> str:
    """en/00-start-here.md -> en, en/02-ai/README.md -> en-2, en/02-ai/03-x.md -> en-2-3"""
    rel = path.relative_to(ROOT).parts
    lang = rel[0]
    if len(rel) == 2:
        return lang
    area = int(rel[1][:2])
    if rel[2] == "README.md":
        return f"{lang}-{area}"
    return f"{lang}-{area}-{int(rel[2][:2])}"


def md_to_html(text: str) -> str:
    html = subprocess.run(["pandoc", "-f", "markdown+lists_without_preceding_blankline+task_lists+autolink_bare_uris-smart", "-t", "html", "--wrap=none"],
                          input=text, capture_output=True, text=True, check=True).stdout
    # pandoc 2.9 wraps <summary> in <p>, which breaks a <details> block; <summary> must be its first child.
    return re.sub(r"<p>(<summary>.*?</summary>)</p>", r"\1", html)


def broken_emphasis(html: str) -> list:
    """Find Markdown emphasis that pandoc did not render, outside code.

    The usual cause is a gender star (Autor*innen): inside **bold** it ends the bold early and leaves
    raw ** on the page; two of them in one paragraph can turn the text between into italics.
    Escape the star in the Markdown (Autor\\*innen).
    """
    text = re.sub(r"<(pre|code)\b.*?</\1>", "", html, flags=re.S)
    found = [m.group(0) for m in re.finditer(r".{0,30}\*\*.{0,30}", text)]
    found += [m.group(0) for m in re.finditer(r".{0,30}[A-Za-zÄÖÜäöüß]<(em|strong)>.{0,30}", text)]
    return found


def bare_gender_stars(md: str) -> list:
    """Find unescaped stars between letters in the Markdown, outside code (Autor*innen, Autor*innenliste).

    One such star renders fine, but a second one in the same paragraph turns the text between them
    into italics, so every gender star is written escaped (Autor\\*innen).
    """
    md = re.sub(r"^```.*?^```", "", md, flags=re.S | re.M)
    md = re.sub(r"`[^`\n]*`", "", md)
    return [m.group(0) for m in re.finditer(r".{0,30}(?<=[A-Za-zÄÖÜäöüß])(?<!\\)\*(?=[a-zäöüß]).{0,20}", md)]


def wrong_quotes(html: str, lang: str) -> list:
    """Find quotation marks that do not fit the language, outside code.

    German text uses „…“, English text uses straight "…" and '. Search strings and other literal
    input belong in `code`, where straight quotes are allowed in both languages.
    """
    text = re.sub(r"<(pre|code)\b.*?</\1>", " ", html, flags=re.S)
    text = unescape(re.sub(r"<[^>]+>", " ", text))
    if lang == "de":
        found = [m.group(0) for m in re.finditer(r".{0,30}[\"”‘’].{0,30}", text)]
        for para in re.split(r"\n\s*\n", text):
            if para.count("„") != para.count("“"):
                found.append("unpaired „…“: " + " ".join(para.split())[:70])
        return found
    return [m.group(0) for m in re.finditer(r".{0,30}[„“”‘’].{0,30}", text)]


def build():
    parity = check_parity.check()
    assert not parity, "EN/DE differ (see tools/check_parity.py):\n" + "\n".join(parity)
    pages, nav, problems = {}, {}, []
    for lang in ("en", "de"):
        files = [ROOT / lang / "00-start-here.md"] + sorted((ROOT / lang).glob("0[1-9]-*/*.md"), key=lambda p: (p.parent.name, p.name != "README.md", p.name))
        for f in files:
            text = f.read_text(encoding="utf-8")
            title = re.match(r"# (.+)", text).group(1).strip()
            html = md_to_html(text)
            problems += [f"{f.relative_to(ROOT)}: …{s}…" for s in broken_emphasis(html)]
            problems += [f"{f.relative_to(ROOT)}: wrong quotes: …{s}…" for s in wrong_quotes(html, lang)]
            problems += [f"{f.relative_to(ROOT)}: unescaped gender star: …{s}…" for s in bare_gender_stars(text)]

            def fix(m, f=f):
                href = m.group(1)
                if href.startswith(TEMPLATE_URL) and not (TEMPLATES / href[len(TEMPLATE_URL):]).is_file():
                    problems.append(f"{f.relative_to(ROOT)}: link to a missing template: {href}")
                if href.startswith(("http://", "https://")):
                    return f'href="{href}" target="_blank" rel="noopener"'
                if href.endswith(".md"):
                    return f'href="#{route_of((f.parent / href).resolve())}"'
                return m.group(0)

            html = re.sub(r'href="([^"]+)"', fix, html)
            r = route_of(f)
            pages[r] = {"title": title, "html": html}
            nav.setdefault(lang, [])
            if r.count("-") == 1:
                nav[lang].append({"id": r, "title": title, "guides": []})
            elif r.count("-") == 2:
                nav[lang][-1]["guides"].append({"id": r, "title": title})
    assert not problems, "formal problems (escape gender stars as \\*; German quotes „…“, English \"…\"; template links must exist):\n" + "\n".join(problems)
    counts = {lang: sum(len(a["guides"]) for a in nav[lang]) for lang in nav}
    assert counts["en"] == counts["de"], f"guide count differs between languages: {counts}"
    data = json.dumps({"pages": pages, "nav": nav}, ensure_ascii=False).replace("</", "<\\/")
    template = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(template.replace("{{GUIDES}}", str(counts["en"])).replace("/*DATA*/", data), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(pages)} pages, {counts['en']} guides per language, {OUT.stat().st_size // 1024} KB")
    copy_templates()


def copy_templates():
    """Copy templates/en and templates/de to site/templates, after checking that both hold the same files."""
    names = {lang: sorted(p.name for p in (TEMPLATES / lang).iterdir() if p.is_file()) for lang in ("en", "de")}
    assert names["en"] == names["de"], f"templates differ between languages: {names}"
    dest = OUT.parent / "templates"
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(TEMPLATES, dest)
    print(f"copied {len(names['en'])} templates per language to {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    build()
