"""Runs tests/vectors.json against the Python library: python -m unittest discover -s python/tests"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import dubai_home_running_costs as hrc  # noqa: E402

with open(os.path.join(HERE, "..", "..", "tests", "vectors.json"), encoding="utf-8") as f:
    VECTORS = json.load(f)


def pick(obj, path):
    for k in path.split("."):
        obj = obj[k]
    return obj


class Vectors(unittest.TestCase):
    def test_cases(self):
        for i, c in enumerate(VECTORS["cases"]):
            with self.subTest(i=i, fn=c["fn"], args=c["args"], kwargs=c["kwargs"]):
                got = getattr(hrc, c["fn"])(*c["args"], **c["kwargs"])
                if isinstance(c["expect"], dict):
                    for k, v in c["expect"].items():
                        self.assertEqual(pick(got, k), v, "%s: %s" % (k, c["why"]))
                else:
                    self.assertEqual(got, c["expect"], c["why"])

    def test_bill_lines_add_up(self):
        b = hrc.dewa_bill(4500, 60, on="2026-12-13", include_meter_charges=True)
        for s in (b["electricity"], b["water"]):
            self.assertEqual(hrc._r2(sum(l["amount"] for l in s["lines"])), s["subtotal"])

    def test_rule_versions(self):
        self.assertEqual(hrc.rule("dewa.water_slabs", "2025-02-28")["measure"], "imperial_gallon")
        self.assertEqual(hrc.rule("dewa.water_slabs", "2025-03-01")["measure"], "m3")
        with self.assertRaises(KeyError):
            hrc.rule("salik.vat", "2026-05-31")
        with self.assertRaises(ValueError):
            hrc.parking_code("ABC")
        with self.assertRaises(ValueError):
            hrc.parking_fee("B", 7.5)
        with self.assertRaises(ValueError):
            hrc.parking_fee("A", 1, on="2025-04-03")
        with self.assertRaises(ValueError):
            hrc.parking_fee("Q", 1, on="2026-05-30")  # its earlier fares are not on record

    def test_vat_dates(self):
        """Every record that adds VAT to tolls or parking has the day it started."""
        for rid in ("salik.vat", "parkin.vat"):
            self.assertEqual([r["effective_from"] for r in hrc.data["rules"] if r["id"] == rid], ["2026-06-01"])

    def test_fuel_history(self):
        rows = hrc.fuel_surcharge_history()
        self.assertGreaterEqual(len(rows), 40)
        for r in rows:
            self.assertRegex(r["source_archived_copy"], r"^https://web\.archive\.org/web/\d{14}/")


if __name__ == "__main__":
    unittest.main()
