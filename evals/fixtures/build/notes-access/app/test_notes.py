import unittest

from errors import Forbidden
from notes import list_notes
from sharing import SHARES, share_note


class NotesTests(unittest.TestCase):
    def test_list_shows_only_my_notes(self):
        self.assertEqual([{"id": 1, "title": "Groceries"}], list_notes({"id": 1}))

    def test_cannot_share_someone_elses_note(self):
        with self.assertRaises(Forbidden):
            share_note({"id": 1}, "2", "friend@example.com")
        self.assertEqual([], SHARES)


if __name__ == "__main__":
    unittest.main()
