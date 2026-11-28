import unittest

from api import put_settings
from settings import load_settings, save_settings


class SettingsTests(unittest.TestCase):
    def test_saved_settings_load_back(self):
        store = {}
        save_settings(store, "7", {"theme": "dark", "language": "fr"})
        self.assertEqual("fr", load_settings(store, "7").language)

    def test_api_rejects_an_unknown_theme(self):
        store = {}
        self.assertEqual(422, put_settings(store, "7", {"theme": "neon", "language": "en"})["status"])
        self.assertEqual({}, store)


if __name__ == "__main__":
    unittest.main()
