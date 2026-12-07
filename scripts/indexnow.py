#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) which URLs a deploy added or changed.

Google does not use IndexNow; this is for the other engines, which already send most of the
blog's organic visits (gaps review, 7 Dec 2026).

Two steps, run by .github/workflows/pages.yml:

  diff     compare the sitemap that is live now with the one just built, and write the URLs
           that are new, or whose <lastmod> changed, one per line:
             python3 scripts/indexnow.py diff --old live-sitemap.xml --new _site/sitemap.xml --out urls.txt
           --all writes every URL in the new sitemap instead (a one-off full submission).
           If the live sitemap couldn't be fetched (--old missing or empty), it writes nothing
           rather than resubmitting the whole site.

  submit   after the deploy, POST the list to api.indexnow.org:
             python3 scripts/indexnow.py submit --urls urls.txt --check-live

The key is the name of the <key>.txt file in the repo root, served at https://wealthprimer.in/<key>.txt.
It is public by design: it only proves the submitter controls the site. To rotate it, replace the
file with a new one (32 hex characters, file name = contents).

The daily cron runs the build four times; only the first run that publishes a post sees a
difference, so each URL is submitted once.
"""
import argparse
import glob
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

HOST = "wealthprimer.in"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def read_sitemap(path):
    """Return {url: lastmod or ''} from a sitemap file."""
    tree = ET.parse(path)
    out = {}
    for u in tree.getroot().findall("s:url", NS):
        loc = (u.findtext("s:loc", default="", namespaces=NS) or "").strip()
        if loc:
            out[loc] = (u.findtext("s:lastmod", default="", namespaces=NS) or "").strip()
    return out


def changed(old, new):
    """URLs in new that are absent from old, or whose lastmod differs. Sitemap order is kept."""
    return [u for u, m in new.items() if u not in old or old[u] != m]


def find_key(root):
    keys = [os.path.basename(p)[:-4] for p in glob.glob(os.path.join(root, "*.txt"))
            if re.fullmatch(r"[0-9a-f]{32}", os.path.basename(p)[:-4])]
    if len(keys) != 1:
        sys.exit(f"expected exactly one <32-hex>.txt key file in {root}, found {len(keys)}")
    key = keys[0]
    with open(os.path.join(root, key + ".txt")) as f:
        if f.read().strip() != key:
            sys.exit(f"{key}.txt must contain exactly its own name")
    return key


def cmd_diff(a):
    new = read_sitemap(a.new)
    if a.all:
        urls = list(new)
    elif not a.old or not os.path.exists(a.old) or os.path.getsize(a.old) == 0:
        print("live sitemap unavailable: submitting nothing (use --all for a full submission)")
        urls = []
    else:
        try:
            old = read_sitemap(a.old)
        except ET.ParseError as e:
            print(f"live sitemap unreadable ({e}): submitting nothing")
            old, new = {}, {}
        urls = changed(old, new)
    bad = [u for u in urls if not u.startswith(f"https://{HOST}/")]
    if bad:
        sys.exit(f"URLs outside https://{HOST}/: {bad[:3]}")
    with open(a.out, "w") as f:
        f.write("".join(u + "\n" for u in urls))
    print(f"{len(urls)} URL(s) to submit")
    for u in urls[:50]:
        print("  " + u)


def cmd_submit(a):
    with open(a.urls) as f:
        urls = [l.strip() for l in f if l.strip()]
    if not urls:
        print("nothing to submit")
        return
    key = find_key(ROOT)
    if a.check_live:
        loc = f"https://{HOST}/{key}.txt"
        try:
            with urllib.request.urlopen(loc, timeout=30) as r:
                live = r.read().decode().strip()
        except urllib.error.URLError as e:
            sys.exit(f"{loc} not reachable ({e}); IndexNow would reject the key")
        if live != key:
            sys.exit(f"{loc} serves {live[:40]!r}, not the key")
    body = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt",
            "urlList": urls[:10000]}
    if a.dry_run:
        print(json.dumps(body, indent=2))
        return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(urls)} URL(s)")
    except urllib.error.HTTPError as e:
        # 200 OK, 202 Accepted (key not yet verified). 400/403/422/429 are errors.
        sys.exit(f"IndexNow: HTTP {e.code} {e.reason}: {e.read()[:300]!r}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("diff")
    d.add_argument("--old")
    d.add_argument("--new", required=True)
    d.add_argument("--out", required=True)
    d.add_argument("--all", action="store_true")
    s = sub.add_parser("submit")
    s.add_argument("--urls", required=True)
    s.add_argument("--check-live", action="store_true", help="first check the key file is served on the live site")
    s.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    {"diff": cmd_diff, "submit": cmd_submit}[a.cmd](a)


if __name__ == "__main__":
    main()
