#!/usr/bin/env python3
"""Export every page the growth dashboard should know about, for Looker Studio.

Search Console and GA4 only list pages that got an impression or a visit, so a page Google
never shows is invisible in the report. This file is the other side of the join: one row per
post, guide and tool, with the facts the report groups by (series, publish month, live or
scheduled). Upload it to the "wealthprimer weekly log" Google Sheet, tab `inventory`, replacing
the old rows, then blend it with Search Console / GA4 on `page_path` (left side = this file).

    python3 scripts/export_dashboard_inventory.py            # writes _review/dashboard/inventory.csv
    python3 scripts/export_dashboard_inventory.py --today 2026-12-07

Columns
  page_path       /2026/10/19/arbitrage-funds/  (the join key: path only, trailing slash)
  url             https://wealthprimer.in + page_path
  kind            post | guide | tool
  title, series   front matter (series is blank for guides and tools)
  publish_date    YYYY-MM-DD
  publish_month   YYYY-MM
  days_live       days since publish_date (negative = scheduled)
  live            yes | no
  needs_review    tax | regulation | insurance | blank
  term            glossary term, if any
"""
import argparse
import csv
import glob
import os
import re
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://wealthprimer.in"


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    fm = {}
    if not m:
        return fm
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if km:
            v = km.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[km.group(1)] = v
    return fm


def rows(today):
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "_posts", "*.markdown"))):
        name = os.path.basename(p)
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})-(.+)\.markdown$", name)
        if not m:
            continue
        y, mo, d, slug = m.groups()
        fm = front_matter(p)
        out.append(("post", f"/{y}/{mo}/{d}/{slug}/", date(int(y), int(mo), int(d)), fm))
    for kind, folder in (("guide", "_guides"), ("tool", "_tools")):
        for p in sorted(glob.glob(os.path.join(ROOT, folder, "*.md"))):
            fm = front_matter(p)
            name = os.path.splitext(os.path.basename(p))[0]
            dm = re.match(r"(\d{4})-(\d{2})-(\d{2})", fm.get("date", ""))
            pub = date(*map(int, dm.groups())) if dm else None
            out.append((kind, f"/{kind}s/{name}/", pub, fm))
    result = []
    for kind, path, pub, fm in out:
        days = (today - pub).days if pub else ""
        result.append({
            "page_path": path,
            "url": SITE + path,
            "kind": kind,
            "title": fm.get("title", ""),
            "series": fm.get("series", "") if kind == "post" else "",
            "publish_date": pub.isoformat() if pub else "",
            "publish_month": pub.strftime("%Y-%m") if pub else "",
            "days_live": days,
            "live": "yes" if pub and pub <= today else "no",
            "needs_review": fm.get("needs_review", ""),
            "term": fm.get("term", ""),
        })
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--today", default=date.today().isoformat())
    ap.add_argument("--out", default=os.path.join(ROOT, "_review", "dashboard", "inventory.csv"))
    a = ap.parse_args()
    today = date.fromisoformat(a.today)
    data = rows(today)
    paths = [r["page_path"] for r in data]
    assert len(paths) == len(set(paths)), "duplicate page_path"
    assert all(r["page_path"].startswith("/") and r["page_path"].endswith("/") for r in data)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0].keys()))
        w.writeheader()
        w.writerows(data)
    live = sum(r["live"] == "yes" for r in data)
    print(f"{len(data)} rows ({live} live as of {today}) -> {os.path.relpath(a.out, ROOT)}")


if __name__ == "__main__":
    main()
