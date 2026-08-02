import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class CourseEngineTest(unittest.TestCase):
    def test_static_engine_has_no_reference_course_identity(self):
        expected = [
            ROOT / "src/build/build.py",
            ROOT / "src/web/index.html",
            ROOT / "src/web/js/render.js",
            ROOT / "src/web/css/course.css",
        ]
        for path in expected:
            self.assertTrue(path.is_file(), path)

        corpus = "\n".join(path.read_text(errors="ignore") for path in expected)
        self.assertNotIn("backend-system-design-course", corpus)
        self.assertNotIn("後端系統設計", corpus)


if __name__ == "__main__":
    unittest.main()
