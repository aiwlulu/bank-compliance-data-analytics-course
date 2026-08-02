import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
OFFICIAL_HOSTS = {
    "law.fsc.gov.tw",
    "www.fatf-gafi.org",
    "www.bis.org",
    "www.wolfsberg-group.org",
    "law.moj.gov.tw",
}


class ContentContractTest(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "course/course.config.json").read_text())

    def test_every_chapter_has_two_case_first_units(self):
        for chapter in self.config["chapters"]:
            path = ROOT / "course/data" / f'{chapter["source"]}.json'
            blob = json.loads(path.read_text())
            self.assertEqual(blob["chapter"], chapter["code"])
            self.assertEqual(len(blob["units"]), 2, chapter["code"])
            for unit in blob["units"]:
                self.assertGreaterEqual(len(unit["assessment"]), 60, unit["id"])
                self.assertTrue(unit["sources"], unit["id"])
                self.assertIn("decision", unit)
                self.assertIn("ai_boundary", unit)

    def test_regulatory_sources_use_official_hosts(self):
        source_count = 0
        for chapter in self.config["chapters"]:
            blob = json.loads((ROOT / "course/data" / f'{chapter["source"]}.json').read_text())
            for unit in blob["units"]:
                for source in unit["sources"]:
                    source_count += 1
                    self.assertIn(urlparse(source["url"]).netloc, OFFICIAL_HOSTS)
                    self.assertRegex(source["checked"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertGreaterEqual(source_count, 20)


if __name__ == "__main__":
    unittest.main()
