import json
import tempfile
import unittest

from report import build_report


class ReportTests(unittest.TestCase):
    def test_report(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump([{"title": "Hello World", "views": 3}], f)
        self.assertEqual(build_report(f.name), [{"slug": "hello-world", "views": 3}])


if __name__ == "__main__":
    unittest.main()
