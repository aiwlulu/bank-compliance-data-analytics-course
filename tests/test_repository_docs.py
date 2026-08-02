import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryDocsTest(unittest.TestCase):
    def test_core_docs_explain_scope_and_safety(self):
        readme = (ROOT / "README.md").read_text()
        product = (ROOT / "PRODUCT.md").read_text()
        design = (ROOT / "DESIGN.md").read_text()
        corpus = "\n".join((readme, product, design))
        for phrase in ("臺灣", "作品集", "合成資料", "非法律意見", "AI"):
            self.assertIn(phrase, corpus)
        self.assertIn("make build", readme)
        self.assertIn("python3 labs/name_screening.py", readme)

    def test_readme_relative_links_resolve(self):
        readme = (ROOT / "README.md").read_text()
        for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", readme):
            if target.startswith(("http://", "https://", "#")):
                continue
            self.assertTrue((ROOT / target).exists(), target)

    def test_repository_has_no_reference_course_identity(self):
        files = [
            *ROOT.glob("*.md"),
            *ROOT.glob("course/**/*.json"),
            *ROOT.glob("src/**/*.*"),
        ]
        text_suffixes = {".css", ".html", ".js", ".json", ".md", ".py"}
        corpus = "\n".join(
            path.read_text(errors="ignore")
            for path in files
            if path.is_file() and path.suffix in text_suffixes
        )
        self.assertNotIn("backend-system-design-course", corpus)
        self.assertNotIn("後端系統設計實戰課程", corpus)

    def test_icon_only_buttons_have_accessible_names(self):
        index = (ROOT / "src/web/index.html").read_text()
        keys = (ROOT / "src/web/js/keys.js").read_text()
        self.assertRegex(index, r'id="expandAll"[^>]+aria-label=')
        self.assertRegex(index, r'id="playlistOnlyTodo"[^>]+aria-label=')
        self.assertRegex(keys, r'data-close[^>]+aria-label=')


if __name__ == "__main__":
    unittest.main()
