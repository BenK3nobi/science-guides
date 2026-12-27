#!/usr/bin/env python3
# SPDX-License-Identifier: MIT (see tools/LICENSE)
"""Check every web link in the guides and report the ones that need a person.

Usage:  python3 tools/check_links.py            (checks en/, de/, templates/ and README.md)
        python3 tools/check_links.py en/02-ai   (checks only these files or folders)

DOIs are checked against the doi.org handle API, so publishers that block scripts do not matter
for them. Other links are fetched with a normal GET request. Hosts in BLOCKS_SCRIPTS are known to
refuse automated visits; a failure there is listed as "check in a browser", not as broken.
Timeouts and server errors are listed there too, after one retry; only definite failures count as broken.

Exit code: 0 if nothing is broken, 1 if at least one link is broken. Only the standard library is used.
"""
import concurrent.futures as cf
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PATHS = ["en", "de", "templates", "README.md"]

# Hosts that refuse automated checks (December 2026). Check these in a browser.
BLOCKS_SCRIPTS = {
    "dl.acm.org": "403 for scripts",
    "www.sciencedirect.com": "Elsevier, 403 for scripts",
    "www.elsevier.com": "403 for scripts",
    "www.ucl.ac.uk": "403 for scripts",
    "eur-lex.europa.eu": "202 with an empty page for scripts",
    "journals.aps.org": "bot check that never clears",
    "librarians.aps.org": "bot check that never clears",
}

URL_RE = re.compile(r"https?://[^\s<>\]\"'`]+")
DOI_RE = re.compile(r"https?://(?:dx\.)?doi\.org/(10\..+)")
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",
    "Accept": "text/html,application/pdf,*/*",
    "Accept-Language": "en,de;q=0.8",
}


def host(url):
    return url.split("/")[2].lower()


def clean(url):
    """Strip Markdown and punctuation that the pattern picks up at the end of a link.

    Parentheses stay when they are balanced, as in .../Satzung_(2022-03-09).pdf,
    and go when they close a Markdown link, as in [text](https://...).
    """
    while True:
        before = url
        url = url.rstrip(".,;:*_")
        if url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        if url == before:
            return url


def collect(paths):
    """Return {url: [file:line, ...]} for every link in the given Markdown files."""
    found = defaultdict(list)
    files = []
    for p in paths:
        p = ROOT / p
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    for f in files:
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for url in URL_RE.findall(line):
                url = clean(url)
                found[url].append(f"{f.relative_to(ROOT)}:{n}")
    return found


def check(url):
    """Return (status, detail). status is 'ok', 'redirect', 'blocked' or 'broken'.

    Only definite failures count as broken: HTTP 404, 410 and other client errors, an unknown host name,
    or a DOI that is not registered. Timeouts, server errors and refused scripts go to 'blocked'
    (check in a browser), because they often depend on the network the check runs from.
    """
    status, detail = check_once(url)
    if status == "blocked" and host(url) not in BLOCKS_SCRIPTS:
        time.sleep(3)
        status, detail = check_once(url)
    return status, detail


def check_once(url):
    m = DOI_RE.match(url)
    try:
        if m:
            req = urllib.request.Request("https://doi.org/api/handles/" + m.group(1), headers=HEADERS)
            with urllib.request.urlopen(req, timeout=25) as r:
                data = json.load(r)
            if data.get("responseCode") == 1:
                return "ok", "DOI registered"
            return "broken", f"DOI response code {data.get('responseCode')}"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as r:
            final = r.geturl()
            if r.status == 202:
                raise urllib.error.HTTPError(url, 202, "Accepted", r.headers, None)
        if host(final).removeprefix("www.") != host(url).removeprefix("www."):
            return "redirect", f"now at {final}"
        return "ok", ""
    except urllib.error.HTTPError as e:
        code = e.code
        detail = f"HTTP {code}"
        if m and code == 404:
            return "broken", "DOI not registered"
    except urllib.error.URLError as e:
        if isinstance(e.reason, socket.gaierror):
            return "broken", f"host not found: {host(url)}"
        code = None
        detail = f"{type(e.reason).__name__}: {str(e.reason)[:80]}"
    except Exception as e:  # timeouts, dropped connections, TLS errors
        code = None
        detail = f"{type(e).__name__}: {str(e)[:80]}"
    if host(url) in BLOCKS_SCRIPTS:
        return "blocked", f"{detail} ({BLOCKS_SCRIPTS[host(url)]})"
    if code is not None and 400 <= code < 500 and code not in (401, 403, 429):
        return "broken", detail
    return "blocked", f"{detail} (refused the script, timed out or is down for a while; check in a browser)"


def main():
    paths = sys.argv[1:] or DEFAULT_PATHS
    links = collect(paths)
    with cf.ThreadPoolExecutor(8) as ex:
        results = dict(zip(links, ex.map(check, links)))

    groups = defaultdict(list)
    for url, (status, detail) in sorted(results.items()):
        groups[status].append((url, detail))

    print(f"{len(links)} links checked: " + ", ".join(f"{len(groups[s])} {s}" for s in ("ok", "redirect", "blocked", "broken")))
    titles = {
        "broken": "Broken (fix these)",
        "redirect": "Moved to another host (update the link if the new page is right)",
        "blocked": "Check in a browser (the site refused the script or did not answer in time)",
    }
    for status in ("broken", "redirect", "blocked"):
        if not groups[status]:
            continue
        print(f"\n{titles[status]}:")
        for url, detail in groups[status]:
            where = ", ".join(links[url][:3]) + (" …" if len(links[url]) > 3 else "")
            print(f"  {url}\n    {detail}; used in {where}")
    return 1 if groups["broken"] else 0


if __name__ == "__main__":
    sys.exit(main())
