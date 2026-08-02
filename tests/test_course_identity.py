import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CourseIdentityTest(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "course/course.config.json").read_text())

    def test_identity_and_scope(self):
        self.assertEqual(
            self.config["site"]["project"],
            "bank-compliance-data-analytics-course",
        )
        self.assertEqual(self.config["site"]["locale"], "zh-Hant-TW")
        self.assertIn("臺灣", self.config["site"]["audience"])
        self.assertIn("非法律意見", self.config["footer"]["disclaimer"])

    def test_ten_chapter_case_first_curriculum(self):
        chapters = self.config["chapters"]
        self.assertEqual(len(chapters), 10)
        self.assertEqual([chapter["code"] for chapter in chapters], [f"CH{i}" for i in range(10)])
        titles = " ".join(chapter["title"] for chapter in chapters)
        for topic in ("法遵", "資料", "KYC", "AML", "制裁", "Power BI", "Capstone"):
            self.assertIn(topic, titles)


if __name__ == "__main__":
    unittest.main()

