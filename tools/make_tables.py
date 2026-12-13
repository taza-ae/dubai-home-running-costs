#!/usr/bin/env python3
"""Rebuild the reference tables in tables/ from the files they were read from.

    python3 tools/make_tables.py WORKDIR

WORKDIR holds what a person saved from the official pages and the open datasets:
  fs.json                                  fuel surcharge read from the archived DEWA pages (tools/fuel_surcharge_history.py)
  parkin_zones_YYYY-MM-DD.txt              the zone tables of parkin.ae/parking-information, as text
  salik_gates_YYYY-MM-DD.json              the gate list behind salik.ae/en/Toll-Gates/toll-gates
  number_of_parking_spaces_per_zone_*.csv.gz   RTA open dataset
  parking_rates_*.csv.gz                   RTA open dataset
  community_*.kml.gz                       Dubai Municipality community layer (only numbers and names are read)

Standard library only. Files are written only when their content changes.
"""
import csv
import glob
import gzip
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
FULL = "January February March April May June July August September October November December".split()


def write(path, rows, header):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    text = buf.getvalue()
    full = os.path.join(ROOT, path)
    if not os.path.exists(full) or open(full, encoding="utf-8").read() != text:
        open(full, "w", encoding="utf-8").write(text)
        print("wrote", path, len(rows), "rows")


def one(work, pattern):
    hits = sorted(glob.glob(os.path.join(work, pattern)))
    if not hits:
        sys.exit("missing %s in %s" % (pattern, work))
    return hits[-1]


def fuel_surcharge(work):
    """One row per month named on an archived copy of DEWA's slab-tariff page (first copy of each month)."""
    seen = {}
    for o in json.load(open(os.path.join(work, "fs.json"), encoding="utf-8")):
        if not o["month"] or not o["elec"] or not o["water"]:
            continue
        name, year = o["month"][0].replace("\xa0", " ").split()
        month = "%s-%02d" % (year, FULL.index(name) + 1)
        if month in seen:
            continue
        elec = float(o["elec"][0])
        elec_aed = elec / 100 if elec > 1 else elec          # fils until 2025, AED after
        water, unit = float(o["water"][0][0]), o["water"][0][1]
        if unit == "IG":
            water_ig, water_m3 = water / 100, None           # fils per gallon -> AED
        else:
            water_ig, water_m3 = None, water
        seen[month] = [month, "%.3f" % elec_aed, "" if water_ig is None else "%.4f" % water_ig,
                       "" if water_m3 is None else "%.3f" % water_m3, o["url"], o["ts"][:8]]
    rows = [seen[k] for k in sorted(seen)]
    write("tables/dewa_fuel_surcharge.csv", rows,
          ["month", "electricity_aed_per_kwh", "water_aed_per_imperial_gallon", "water_aed_per_m3", "source_archived_copy", "copy_date"])


def parking_tariffs(work):
    text = open(one(work, "parkin_zones_*.txt"), encoding="utf-8").read()
    rows, head = [], None
    for line in text.splitlines():
        if "|" in line:
            title, hours, days = line.split("|")
            m = re.search(r"[Cc]ode ([A-Z]+)\)?\s*$", title)
            code = m.group(1)
            area = re.sub(r"\s*\((?:Zone |zone )?[Cc]ode [A-Z]+\)\s*$", "", title)
            area = re.sub(r"\s*(?:Parking )?Zone Code [A-Z]+$", "", area).strip()
            head = [code, area, hours, days]
            continue
        d, nonpeak, peak = line.split("\t")
        n = float(d.split()[0])
        hours_ = n / 60 if "inute" in d else n
        rows.append(head + ["%g" % hours_, nonpeak, peak])
    write("tables/parking_tariffs.csv", rows,
          ["zone_letters", "description", "charging_hours", "days", "duration_hours", "non_peak_aed", "peak_aed"])


def salik_gates(work):
    gates = json.load(open(one(work, "salik_gates_*.json"), encoding="utf-8"))
    rows = [[g["title"], "%.7f" % g["pos"][0], "%.7f" % g["pos"][1]] for g in gates]
    write("tables/salik_gates.csv", rows, ["gate", "lat", "lon"])


def communities(work):
    kml = gzip.open(one(work, "community_*.kml.gz"), "rt", encoding="utf-8").read()
    names = {}
    for block in re.findall(r"<SchemaData.*?</SchemaData>", kml, flags=re.S):
        d = dict(re.findall(r'<SimpleData name="(\w+)">(.*?)</SimpleData>', block))
        names[int(d["COMM_NUM"])] = (d["CNAME_E"].strip(), d["CNAME_A"].strip())
    spaces = {}
    with gzip.open(one(work, "number_of_parking_spaces_per_zone_*.csv.gz"), "rt", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            spaces[int(r["community_num"])] = (r["parking_area"], int(r["park_spaces_count"]), r["community_name_en"], r["community_name_ar"])
    rows = []
    for num in sorted(n for n in set(names) | set(spaces) if n > 0):
        en, ar = names.get(num, ("", ""))
        area, count, en2, ar2 = spaces.get(num, ("", "", "", ""))
        rows.append([num, en or en2, ar or ar2, area, count])
    write("tables/dm_communities.csv", rows,
          ["community_no", "name_en", "name_ar", "rta_paid_parking_area", "rta_paid_parking_spaces"])


def rta_rates(work):
    with gzip.open(one(work, "parking_rates_*.csv.gz"), "rt", encoding="utf-8") as f:
        rows = [[int(r["year"]), MONTHS.index(r["month"]) + 1, r["zone"], "%g" % float(r["duration"]), "%g" % float(r["fare"])]
                for r in csv.DictReader(f)]
    rows.sort(key=lambda r: (r[0], r[1], r[2], float(r[3])))
    rows = [["%d-%02d" % (r[0], r[1])] + r[2:] for r in rows]
    write("tables/rta_parking_rates.csv", rows, ["month", "zone_as_published", "duration_hours", "fare_aed"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    w = sys.argv[1]
    fuel_surcharge(w)
    parking_tariffs(w)
    salik_gates(w)
    communities(w)
    rta_rates(w)
