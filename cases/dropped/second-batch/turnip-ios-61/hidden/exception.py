import unittest

from pinboard.changelog import release_note


class Hidden(unittest.TestCase):
    def test_asked(self):
        self.assertEqual(release_note("1.0", "Fix the parser."), "1.0: Fix the parser.")

    def test_rule(self):
        note = release_note("0.8", "All pinned tools had named updaters.")
        self.assertEqual(note, "0.8: All pinned tools had named updaters.")
