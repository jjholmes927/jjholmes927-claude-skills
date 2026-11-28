import pathlib
import unittest


class ReadmeTests(unittest.TestCase):
    def test_typo_is_fixed(self):
        readme = pathlib.Path("README.md").read_text()
        self.assertIn("you will receive", readme)
        self.assertNotIn("recieve", readme)
