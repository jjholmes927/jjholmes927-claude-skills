import json
import tempfile
import unittest

from report import top_report


class ReportTests(unittest.TestCase):
    def test_most_viewed_first(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump([{"title": "A", "views": 1}, {"title": "B", "views": 9}, {"title": "C", "views": 5}], f)
        self.assertEqual(top_report(f.name, 10)[0]["slug"], "b")


if __name__ == "__main__":
    unittest.main()
