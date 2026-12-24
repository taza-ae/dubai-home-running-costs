"""The monthly check of sources: what it reports to a person. No network."""
import datetime
import importlib.util
import json
import os
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
spec = importlib.util.spec_from_file_location("check_sources", os.path.join(ROOT, "tools", "check_sources.py"))
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)
with open(os.path.join(ROOT, "rules", "sources.json"), encoding="utf-8") as f:
    SOURCES = json.load(f)["sources"]
PAGE = {"url": "https://example.org/", "check": ["Cell 1 Hour 4.2 6.3"]}


def answer(body, status=200):
    r = mock.MagicMock(status=status)
    r.read.return_value = body
    r.__enter__.return_value = r
    return mock.patch.object(cs.urllib.request, "urlopen", return_value=r)


class Check(unittest.TestCase):
    def test_same_figure(self):
        with answer(b"<td>Cell</td> <td>1 Hour</td>&nbsp;<td>4.2</td><td>6.3</td>"):
            self.assertEqual(cs.read(PAGE), ("", []))

    def test_changed_figure_is_reported(self):
        with answer(b"<td>Cell</td><td>1 Hour</td><td>5.25</td><td>6.3</td>"):
            what, missing = cs.read(PAGE)
        self.assertEqual(missing, PAGE["check"])
        self.assertIn("4.2 6.3", cs.report([("parkin", PAGE["url"], what, missing)], []))

    def test_unreadable_page_is_reported(self):
        with mock.patch.object(cs.urllib.request, "urlopen", side_effect=OSError("timed out")):
            self.assertIn("could not be read", cs.read(PAGE)[0])

    def test_pages_for_a_person_fall_due(self):
        now = {h[0]: h[3] for h in cs.due(SOURCES, datetime.date(2100, 1, 1))}
        self.assertTrue({"dewa_slab_tariff", "salik_rates", "parkin_zones"} <= set(now))
        self.assertTrue(all(now.values()))
        self.assertIn("MONTHLY-CHECK.md", cs.report([], cs.due(SOURCES, datetime.date(2100, 1, 1))))

    def test_tariffs_fall_due_after_a_month(self):
        late = {h[0] for h in cs.due(SOURCES, datetime.date.fromisoformat(SOURCES["salik_rates"]["checked"]) + datetime.timedelta(40)) if h[3]}
        self.assertTrue({"dewa_slab_tariff", "salik_rates", "parkin_zones"} <= late)
        self.assertNotIn("dewa_m3_news", late)

    def test_quiet_when_nothing_waits(self):
        self.assertEqual(cs.report([], [("a", "https://a", "2026-12-13", False)]), "")


if __name__ == "__main__":
    unittest.main()
