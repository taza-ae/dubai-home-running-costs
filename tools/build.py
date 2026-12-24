#!/usr/bin/env python3
"""Build the bundled copies of the data, the flat CSV and SOURCES.md from rules/*.json and tables/.

    python3 tools/build.py          write python/dubai_home_running_costs/data.json, js/data.js, records.csv, SOURCES.md
    python3 tools/build.py --check  fail if any of them is out of date, or a record is malformed

Standard library only. Files are written only when their content changes.
"""
import csv
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "dubai-home-running-costs"
VERSION = "1.1.0"
CREDIT = "Source: Taza (https://taza.ae), dubai-home-running-costs, CC BY 4.0"
TOPICS = ["electricity", "water", "sewerage", "housing_fee", "salik", "parking", "district_cooling"]
TABLES = ["dewa_fuel_surcharge", "parking_tariffs", "salik_gates", "dm_communities"]
REQUIRED = ["id", "title", "value", "unit", "applies_to", "effective_from", "effective_from_basis",
            "effective_to", "sources", "kind", "checked"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def load():
    sources = json.load(open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8"))["sources"]
    rules = []
    for t in TOPICS:
        doc = json.load(open(os.path.join(ROOT, "rules", t + ".json"), encoding="utf-8"))
        for r in doc["rules"]:
            rules.append(dict(r, topic=t))
    tables = {}
    for t in TABLES:
        with open(os.path.join(ROOT, "tables", t + ".csv"), encoding="utf-8", newline="") as f:
            tables[t] = list(csv.DictReader(f))
    return sources, rules, tables


def validate(sources, rules, tables):
    errors = []
    seen = set()
    for r in rules:
        name = "%s (%s)" % (r.get("id"), r.get("effective_from"))
        for k in REQUIRED:
            if k not in r:
                errors.append("%s: missing %s" % (name, k))
        key = (r.get("id"), r.get("effective_from"))
        if key in seen:
            errors.append("%s: duplicate id and start date" % name)
        seen.add(key)
        for k in ("effective_from", "effective_to", "checked"):
            if r.get(k) is not None and not DATE.match(r[k]):
                errors.append("%s: %s is not YYYY-MM-DD" % (name, k))
        if r.get("effective_from") and r.get("effective_to") and r["effective_to"] <= r["effective_from"]:
            errors.append("%s: ends before it starts" % name)
        if r.get("kind") != "primary":
            errors.append("%s: only primary sources belong in rules/" % name)
        if not r.get("sources"):
            errors.append("%s: no source" % name)
        for s in r.get("sources", []):
            if s.get("id") not in sources:
                errors.append("%s: unknown source %s" % (name, s.get("id")))
    # versions of one rule must follow each other without gaps or overlaps
    by_id = {}
    for r in rules:
        by_id.setdefault(r["id"], []).append(r)
    for rid, vs in by_id.items():
        vs = sorted(vs, key=lambda v: v["effective_from"] or "")
        for a, b in zip(vs, vs[1:]):
            if a["effective_to"] != b["effective_from"]:
                errors.append("%s: version ending %s is followed by one starting %s" % (rid, a["effective_to"], b["effective_from"]))
        if vs[-1]["effective_to"] is not None:
            errors.append("%s: the latest version has an end date" % rid)
    for sid, s in sources.items():
        if not s.get("url", "").startswith("https://"):
            errors.append("source %s: url must be https" % sid)
        if s.get("archive") and not s["archive"].startswith("https://web.archive.org/web/"):
            errors.append("source %s: archive must be a Wayback Machine copy" % sid)
    communities = {int(c["community_no"]) for c in tables["dm_communities"]}
    for c in tables["dm_communities"]:
        if c["rta_paid_parking_area"] and c["rta_paid_parking_area"] != "AREA %s" % c["community_no"]:
            errors.append("parking area %s is not filed under community %s" % (c["rta_paid_parking_area"], c["community_no"]))
        if not c["name_en"] or not c["name_ar"]:
            errors.append("community %s has no name" % c["community_no"])
    if len(communities) != len(tables["dm_communities"]):
        errors.append("dm_communities: duplicate community number")
    for row in tables["parking_tariffs"]:
        for k in ("duration_hours", "non_peak_aed", "peak_aed"):
            float(row[k])
    for row in tables["dewa_fuel_surcharge"]:
        if not row["source_archived_copy"].startswith("https://web.archive.org/web/"):
            errors.append("fuel surcharge %s: no archived copy" % row["month"])
    return errors


def flat(value):
    return value if isinstance(value, (int, float, str)) or value is None else json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def outputs(sources, rules, tables):
    small = {k: v for k, v in tables.items()}
    bundle = {"name": NAME, "version": VERSION, "credit": CREDIT, "rules": rules, "sources": sources, "tables": small}
    text = json.dumps(bundle, ensure_ascii=False, indent=1) + "\n"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["topic", "id", "title", "value", "unit", "effective_from", "effective_to", "sources", "source_urls", "archived_urls", "checked"])
    for r in rules:
        w.writerow([r["topic"], r["id"], r["title"], flat(r["value"]), r["unit"], r["effective_from"] or "",
                    r["effective_to"] or "", "; ".join("%s (%s)" % (s["id"], s["where"]) for s in r["sources"]),
                    " ".join(sources[s["id"]]["url"] for s in r["sources"]),
                    " ".join(sources[s["id"]]["archive"] or "" for s in r["sources"]).strip(),
                    r["checked"]])
    head = "// Built by tools/build.py from rules/*.json and tables/*.csv. Do not edit by hand.\n"
    md = ["# Sources", "",
          "Every official source behind the records, with the records it backs. Built by `tools/build.py` from",
          "[`rules/sources.json`](rules/sources.json); do not edit by hand. The Arabic text of a law prevails over its English",
          "translation. 'Read by a person' marks a page that refuses automated reading or builds its text in the browser: it is",
          "checked by hand every month ([MONTHLY-CHECK.md](MONTHLY-CHECK.md)). An archived copy is listed where the Internet",
          "Archive holds one that shows the same figures as the live page when we read it.", ""]
    uses = {}
    for r in rules:
        for s in r["sources"]:
            uses.setdefault(s["id"], []).append("`%s`" % r["id"])
    for sid, s in sources.items():
        md.append("## %s" % s["title"])
        md.append("")
        md.append("- Publisher: %s" % s["publisher"])
        md.append("- Address: <%s>" % s["url"])
        if s.get("archive"):
            md.append("- Archived copy: <%s> (%s)" % (s["archive"], s["archive_date"]))
        if s.get("doc_date"):
            md.append("- Date: %s" % s["doc_date"])
        md.append("- Language: %s" % s["language"])
        if s.get("licence"):
            md.append("- Licence: %s" % s["licence"])
        md.append("- Last read: %s%s" % (s["checked"], ", by a person in a browser" if s.get("manual") else ""))
        if uses.get(sid):
            md.append("- Backs: %s" % ", ".join(sorted(set(uses[sid]))))
        if s.get("note"):
            md.append("- Note: %s" % s["note"])
        md.append("")
    return {
        "python/dubai_home_running_costs/data.json": text,
        "js/data.js": head + "export default " + text.rstrip("\n") + ";\n",
        "records.csv": buf.getvalue(),
        "SOURCES.md": "\n".join(md),
    }


def main():
    check = "--check" in sys.argv
    sources, rules, tables = load()
    errors = validate(sources, rules, tables)
    for e in errors:
        print("ERROR", e)
    if errors:
        sys.exit(1)
    stale = []
    for path, text in outputs(sources, rules, tables).items():
        full = os.path.join(ROOT, path)
        old = open(full, encoding="utf-8").read() if os.path.exists(full) else None
        if old != text:
            if check:
                stale.append(path)
            else:
                open(full, "w", encoding="utf-8").write(text)
                print("wrote", path)
    if stale:
        print("out of date, run python3 tools/build.py:", ", ".join(stale))
        sys.exit(1)
    print("%d records from %d sources, %d topics" % (len(rules), len(sources), len(TOPICS)))


if __name__ == "__main__":
    main()
