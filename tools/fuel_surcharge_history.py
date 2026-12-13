#!/usr/bin/env python3
"""Read DEWA's monthly fuel surcharge from every archived copy of its slab-tariff page.

    python3 tools/fuel_surcharge_history.py CACHE_DIR      -> CACHE_DIR/fs.json

dewa.gov.ae refuses automated reading, but the Internet Archive keeps copies of the page
(https://www.dewa.gov.ae/en/consumer/billing/slab-tariff) since 2019. This lists them with the
Wayback CDX API, downloads each distinct copy once into CACHE_DIR, and reads the month named in the
"Fuel Surcharge - <Month Year>" heading and the electricity and water figures under it.
tools/make_tables.py turns fs.json into tables/dewa_fuel_surcharge.csv.
Standard library only; be gentle with the archive (one request a second).
"""
import html
import json
import os
import re
import sys
import time
import urllib.request
import zlib

PAGE = "dewa.gov.ae/en/consumer/billing/slab-tariff"
UA = "Mozilla/5.0 (compatible; dubai-home-running-costs; +https://github.com/taza-ae/dubai-home-running-costs)"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    return zlib.decompress(data, 47) if data[:2] == b"\x1f\x8b" else data


def text_of(raw):
    if raw[:2] == b"\x1f\x8b":
        raw = zlib.decompress(raw, 47)
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r'"\s*class="[^"]*"\s*>', " ", t)            # stray attribute text in some 2025 copies
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))).replace("\xa0", " ")


def read(t):
    month = re.findall(r"Fuel Surcharge\s*-\s*([A-Z][a-z]+)\s+(\d{4})", t)
    i = t.find("Fuel Surcharge - ")
    block = t[i:] if i >= 0 else t
    elec = re.search(r"Electricity\s+(?:D\s*)?([\d.]+)\s*(?:fils\s*/\s*kWh|\(?AED/kWh\)?|/kWh)", block)
    water = re.search(r"Water\s+(?:D\s*)?([\d.]+)\s*(fils\s*/\s*IG|AED/m³|/m³)", t[i:] if i >= 0 else t)
    return {
        "month": sorted({"%s %s" % m for m in month}),
        "elec": [elec.group(1)] if elec else [],
        "water": [[water.group(1), "IG" if "IG" in water.group(2) else "m³"]] if water else [],
    }


def main(cache):
    os.makedirs(cache, exist_ok=True)
    cdx_path = os.path.join(cache, "cdx.json")
    if not os.path.exists(cdx_path):
        url = ("https://web.archive.org/cdx/search/cdx?url=%s&output=json&filter=statuscode:200"
               "&collapse=digest&fl=timestamp,original&from=2019" % PAGE)
        open(cdx_path, "wb").write(get(url))
    rows = json.load(open(cdx_path, encoding="utf-8"))[1:]
    out = []
    for ts, orig in rows:
        path = os.path.join(cache, ts + ".html")
        if not os.path.exists(path) or os.path.getsize(path) < 5000:
            open(path, "wb").write(get("https://web.archive.org/web/%sid_/%s" % (ts, orig)))
            time.sleep(1)
        rec = read(text_of(open(path, "rb").read()))
        rec.update(ts=ts, url="https://web.archive.org/web/%s/%s" % (ts, orig))
        out.append(rec)
        print(ts, rec["month"], rec["elec"], rec["water"])
    json.dump(out, open(os.path.join(cache, "fs.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
