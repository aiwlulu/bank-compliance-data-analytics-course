import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class PortfolioContractTest(unittest.TestCase):
    def test_four_portfolio_projects_cover_core_workflows(self):
        manifest = json.loads((ROOT / "portfolio/manifest.json").read_text())
        self.assertEqual(len(manifest["projects"]), 4)
        joined = " ".join(project["title"] for project in manifest["projects"])
        for topic in ("KYC", "AML", "制裁", "儀表板"):
            self.assertIn(topic, joined)

    def test_every_project_has_responsible_analysis_fields(self):
        manifest = json.loads((ROOT / "portfolio/manifest.json").read_text())
        required = {
            "risk_hypothesis",
            "dataset",
            "deliverables",
            "ai_prompt",
            "validation",
            "governance",
        }
        for project in manifest["projects"]:
            self.assertTrue(required.issubset(project), project["id"])
            self.assertTrue(project["dataset"].startswith("datasets/synthetic_"))


if __name__ == "__main__":
    unittest.main()
