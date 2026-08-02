import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.build import audit


class AuditDepthTest(unittest.TestCase):
    def test_unit_official_sources_count_as_evidence_coverage(self):
        units = [
            {
                "unit": {
                    "id": "ch1-u1",
                    "name": "法遵案例",
                    "type": "case-study",
                    "assessment": "足夠長的可操作實作說明" * 10,
                    "sources": [{"url": "https://law.fsc.gov.tw/example"}],
                }
            }
        ]
        opts = {
            "requireAssessment": ["case-study"],
            "requireEvidence": None,
            "minAssessmentChars": 60,
            "minCitations": 1,
        }
        with tempfile.TemporaryDirectory() as temp:
            report = audit.Report()
            with patch.object(audit, "DATA", Path(temp)):
                audit.audit_depth({}, units, opts, report)

        warnings = [
            message
            for section, level, message, _ in report.rows
            if section == "內容深度" and level == "warn" and message.startswith("實證查核")
        ]
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()
