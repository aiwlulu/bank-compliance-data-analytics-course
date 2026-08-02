import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.build import verify_links


class VerifyLinksTest(unittest.TestCase):
    def test_zero_video_course_is_valid(self):
        course = {"chapters": [{"code": "CH0", "units": [{"id": "ch0-u1", "drills": []}]}]}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "course.json"
            path.write_text(json.dumps(course))
            with patch.object(verify_links, "COURSE", path), patch.object(
                verify_links.sys, "argv", ["verify_links.py"]
            ):
                result = verify_links.main()
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
