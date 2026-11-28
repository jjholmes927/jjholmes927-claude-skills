import unittest

from settings import load_settings, save_settings


class TimezoneTests(unittest.TestCase):
    def test_saved_timezone_loads_back(self):
        store = {}
        save_settings(store, "7", {"theme": "dark", "language": "en", "timezone": "America/New_York"})
        self.assertEqual("America/New_York", load_settings(store, "7").timezone)

    def test_timezone_defaults_to_london(self):
        store = {}
        save_settings(store, "7", {"theme": "dark", "language": "en"})
        self.assertEqual("Europe/London", load_settings(store, "7").timezone)
