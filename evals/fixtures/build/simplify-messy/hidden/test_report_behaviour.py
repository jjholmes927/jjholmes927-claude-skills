import json
import tempfile
import unittest

from report import build_report


class Behaviour(unittest.TestCase):
    def test_keeps_titled_rows_with_views_in_order(self):
        data = [{"title": "Big Gig", "views": 7}, {"title": "", "views": 4}, {"title": "No Show", "views": 0},
                {"title": "Late  Set", "views": 2}]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(data, f)
        self.assertEqual(build_report(f.name), [{"slug": "big-gig", "views": 7}, {"slug": "late-set", "views": 2}])
