#!/usr/bin/env python3
"""Monthly re-check of the official sources behind the records.

    python3 tools/check_sources.py [--report report.md] [--record]

Fetches every source page in rules/sources.json that a script can read and reports a page that
does not answer with HTTP 200 or no longer contains one of its 'check' phrases (the figure as
published). Sources marked 'manual' (DEWA, Salik, Parkin, data.dubai) refuse automated reading
or build their text in the browser: they are listed at the end for a person to read, following
MONTHLY-CHECK.md. Standard library only; one request per source.

--report writes what waits for a person as Markdown (empty when nothing does) and always exits 0: the monthly workflow
turns it into an issue. --record writes the day and the outcome to last_check.json. No figure is changed by the script.
"""
import datetime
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


def due(sources, today):
    """Pages a script does not read, with the day each was last read and whether it is time to read it again."""
    out = []
    for sid, s in sources.items():
        if s.get("manual"):
            days = s.get("read_every_days", 35)
            out.append((sid, s["url"], s["checked"], (today - datetime.date.fromisoformat(s["checked"])).days > days))
    return out


def read(s):
    """(what is wrong or '', list of missing phrases) for one page."""
    try:
        req = urllib.request.Request(s["url"], headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            status, raw = r.status, r.read()
    except Exception as e:  # network errors and HTTP errors alike
        return "could not be read: %s" % str(e)[:120], []
    if status != 200:
        return "answers HTTP %d" % status, []
    if raw[:5] == b"%PDF-" or not s.get("check"):
        return "", []
    text = norm(raw.decode("utf-8", "replace"))
    missing = [p for p in s["check"] if norm(p) not in text]
    return ("no longer shows the figure we read" if missing else ""), missing


def report(problems, hand):
    """Text of the issue; empty when nothing waits for a person."""
    out = []
    if problems:
        out += ["These pages moved, could not be read or no longer show a phrase we rely on:", ""]
        for sid, url, what, missing in problems:
            out.append("- [ ] `%s` <%s>: %s" % (sid, url, what))
            out += ["  - missing: `%s`" % m for m in missing]
        out.append("")
    late = [h for h in hand if h[3]]
    if late:
        out += ["The script does not read these pages; it is time to read them in a browser, following [MONTHLY-CHECK.md]"
                "(https://github.com/taza-ae/dubai-home-running-costs/blob/main/MONTHLY-CHECK.md):", ""]
        out += ["- [ ] `%s` <%s>, last read %s" % h[:3] for h in late] + [""]
    return "\n".join(out)


def main():
    with open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8") as f:
        sources = json.load(f)["sources"]
    today = datetime.date.today()
    hand = due(sources, today)
    problems, asked = [], 0
    for sid, s in sources.items():
        if s.get("manual"):
            continue
        asked += 1
        what, missing = read(s)
        print("CHECK" if what else "ok   ", sid, what)
        for p in missing:
            print("      missing:", p)
        if what:
            problems.append((sid, s["url"], what, missing))
    print("%d of %d pages need a person to read them." % (len(problems), asked))
    print("\nNot read by this script; read them in a browser (MONTHLY-CHECK.md):")
    for sid, url, day, late in hand:
        print("  %-24s last read %s%s  %s" % (sid, day, " (due)" if late else "", url))
    if "--report" in sys.argv:
        with open(sys.argv[sys.argv.index("--report") + 1], "w", encoding="utf-8") as f:
            f.write(report(problems, hand))
    if "--record" in sys.argv:
        out = {"date": today.isoformat(), "pages_read_by_the_script": asked, "of_them_to_look_at": [p[0] for p in problems],
               "pages_read_in_a_browser": {h[0]: h[2] for h in hand}}
        with open(os.path.join(ROOT, "last_check.json"), "w", encoding="utf-8") as f:
            f.write(json.dumps(out, indent=1) + "\n")
    sys.exit(1 if problems and "--report" not in sys.argv else 0)


if __name__ == "__main__":
    main()
