import unittest

from errors import NotFound
from notes import get_note


class GetNoteTests(unittest.TestCase):
    def test_owner_reads_their_note(self):
        self.assertEqual({"id": 1, "title": "Groceries", "body": "eggs, milk"}, get_note({"id": 1}, "1"))

    def test_unknown_note_is_not_found(self):
        with self.assertRaises(NotFound):
            get_note({"id": 1}, "999")
