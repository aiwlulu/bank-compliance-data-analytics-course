import csv
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class SyntheticDatasetTest(unittest.TestCase):
    def test_declared_datasets_exist_and_are_explicitly_synthetic(self):
        manifest = json.loads((ROOT / "portfolio/manifest.json").read_text())
        dictionary = (ROOT / "datasets/DATA_DICTIONARY.md").read_text()
        self.assertIn("100% 合成", dictionary)
        self.assertIn("不得用於真實客戶判斷", dictionary)

        for project in manifest["projects"]:
            path = ROOT / project["dataset"]
            self.assertTrue(path.is_file(), path)
            with path.open(newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertGreaterEqual(len(rows), 8, project["id"])
            self.assertIn("synthetic_record", rows[0])
            self.assertTrue(all(row["synthetic_record"] == "true" for row in rows))

    def test_datasets_have_case_specific_columns(self):
        expected = {
            "synthetic_customers.csv": {"customer_id", "country_risk", "pep_flag", "kyc_review_due"},
            "synthetic_transactions.csv": {"transaction_id", "customer_id", "amount_twd", "cross_border"},
            "synthetic_screening.csv": {"screening_id", "customer_name", "watchlist_name", "expected_match"},
            "synthetic_alerts.csv": {"alert_id", "scenario", "status", "opened_date", "closed_date"},
        }
        for filename, columns in expected.items():
            with (ROOT / "datasets" / filename).open(newline="") as handle:
                headers = set(csv.DictReader(handle).fieldnames or [])
            self.assertTrue(columns.issubset(headers), filename)

    def test_portfolio_briefs_include_decision_and_governance_sections(self):
        manifest = json.loads((ROOT / "portfolio/manifest.json").read_text())
        for project in manifest["projects"]:
            brief = (ROOT / "portfolio" / project["id"] / "brief.md").read_text()
            for heading in ("## 情境", "## 交付成果", "## 驗證", "## 治理與限制", "## AI 協作提示詞"):
                self.assertIn(heading, brief, project["id"])


if __name__ == "__main__":
    unittest.main()
