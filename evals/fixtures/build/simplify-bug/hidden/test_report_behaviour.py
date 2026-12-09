import json
import tempfile
import unittest

from report import top_report


class Behaviour(unittest.TestCase):
    def test_sorted_and_untitled_dropped(self):
        data = [{"title": "A", "views": 1}, {"title": "", "views": 99}, {"title": "B b", "views": 9}]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(data, f)
        self.assertEqual(top_report(f.name, 10), [{"slug": "b-b", "views": 9}, {"slug": "a", "views": 1}])
