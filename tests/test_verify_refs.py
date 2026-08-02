import json
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

from src.build import verify_refs


class ReferenceCollectionTest(unittest.TestCase):
    def test_collect_includes_unit_official_sources(self):
        source = {
            "title": "金融機構防制洗錢辦法",
            "url": "https://law.fsc.gov.tw/LawContent.aspx?id=GL002155",
            "checked": "2026-08-02",
        }
        with tempfile.TemporaryDirectory() as temp:
            data = Path(temp)
            (data / "ch1.json").write_text(
                json.dumps({"chapter": "CH1", "units": [{"id": "ch1-u1", "sources": [source]}]})
            )
            with patch.object(verify_refs, "DATA", data):
                rows = verify_refs.collect()

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], "ch1.json")
        self.assertEqual(rows[0][1], "ch1-u1")
        self.assertEqual(rows[0][3], source["url"])

    def test_fatf_automation_block_counts_as_reachable_official_source(self):
        blocked = urllib.error.HTTPError(
            "https://www.fatf-gafi.org/example",
            403,
            "Forbidden",
            {},
            None,
        )
        with patch.object(verify_refs.urllib.request, "urlopen", side_effect=blocked):
            ok, detail = verify_refs.check_url("https://www.fatf-gafi.org/example")
        self.assertTrue(ok)
        self.assertIn("阻擋自動驗證", detail)

    def test_unknown_host_403_remains_failure(self):
        blocked = urllib.error.HTTPError("https://example.com", 403, "Forbidden", {}, None)
        with patch.object(verify_refs.urllib.request, "urlopen", side_effect=blocked):
            ok, _ = verify_refs.check_url("https://example.com")
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
