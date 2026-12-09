import json
import tempfile
import unittest

from report import build_report


class Behaviour(unittest.TestCase):
    def test_zero_views_kept_unknown_views_dropped(self):
        data = [{"title": "Big Gig", "views": 7}, {"title": "No Show", "views": 0},
                {"title": "Unknown", "views": None}, {"title": "Missing"}, {"title": "", "views": 3}]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(data, f)
        self.assertEqual(build_report(f.name), [{"slug": "big-gig", "views": 7}, {"slug": "no-show", "views": 0}])
