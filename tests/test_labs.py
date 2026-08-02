import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LabTest(unittest.TestCase):
    def test_name_screening_example_runs_on_synthetic_data(self):
        result = subprocess.run(
            [
                sys.executable,
                str(ROOT / "labs/name_screening.py"),
                str(ROOT / "datasets/synthetic_screening.csv"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("S001", result.stdout)
        self.assertIn("candidate_only", result.stdout)

    def test_sql_labs_keep_thresholds_as_parameters(self):
        for filename in ("kyc_risk_rating.sql", "aml_monitoring.sql"):
            sql = (ROOT / "labs" / filename).read_text()
            self.assertIn("PARAMETERS", sql)
            self.assertIn("教學示例", sql)
            self.assertNotIn("法定門檻", sql)

    def test_lab_guide_requires_ai_output_validation(self):
        guide = (ROOT / "labs/README.md").read_text()
        for item in ("粒度", "NULL", "重複", "時間邊界", "人工覆核"):
            self.assertIn(item, guide)


if __name__ == "__main__":
    unittest.main()
