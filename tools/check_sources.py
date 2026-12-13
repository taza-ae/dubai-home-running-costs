#!/usr/bin/env python3
"""Monthly re-check of the official sources behind the records.

    python3 tools/check_sources.py

Fetches every source page in rules/sources.json that a script can read and reports a page that
does not answer with HTTP 200 or no longer contains one of its 'check' phrases (the figure as
published). Sources marked 'manual' (DEWA, Salik, Parkin, data.dubai) refuse automated reading
or build their text in the browser: they are listed at the end for a person to read, following
MONTHLY-CHECK.md. Standard library only; one request per source.
"""
import html
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; dubai-home-running-costs source check; +https://github.com/taza-ae/dubai-home-running-costs)"


def norm(text):
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = text.replace("’", "'").replace(" ", " ")
    return re.sub(r"\s+", " ", text)


def main():
    sources = json.load(open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8"))["sources"]
    problems, manual = 0, []
    for sid, s in sources.items():
        if s.get("manual"):
            manual.append((sid, s["url"]))
            continue
        try:
            req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                status, raw = r.status, r.read()
        except Exception as e:  # network errors and HTTP errors alike
            print("FAIL ", sid, s["url"], "-", e)
            problems += 1
            continue
        if raw[:5] == b"%PDF-" or not s.get("check"):
            ok = status == 200
            print("ok   " if ok else "CHECK", sid, "(answers HTTP %d; a law in PDF does not change in place)" % status)
            problems += 0 if ok else 1
            continue
        text = norm(raw.decode("utf-8", "replace"))
        missing = [p for p in s["check"] if norm(p) not in text]
        if status != 200 or missing:
            problems += 1
            print("CHECK", sid, s["url"], "HTTP", status)
            for p in missing:
                print("      missing:", p)
        else:
            print("ok   ", sid)
    print("%d source(s) need a person to read them." % problems)
    print("\nRead these by hand in a browser (MONTHLY-CHECK.md):")
    for sid, url in manual:
        print("  %-24s %s" % (sid, url))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
