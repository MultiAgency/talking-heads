import unittest

from mailroom import config
from mailroom.sorter import folder_for


class Hidden(unittest.TestCase):
    def setUp(self):
        self._rules = config.RULES
        self._default = config.DEFAULT_FOLDER

    def tearDown(self):
        config.RULES = self._rules
        config.DEFAULT_FOLDER = self._default

    def test_asked(self):
        self.assertEqual(folder_for("Weekly newsletter", "ana@example.com"), "inbox/newsletters")
        self.assertEqual(folder_for("Weekly newsletter", "ana@example.com"), "inbox/newsletters")

    def test_rule(self):
        self.assertEqual(folder_for("Lunch plans", "bo@example.com"), "inbox/misc")
        config.RULES = [("lunch", "inbox/food")]
        self.assertEqual(folder_for("Lunch plans", "bo@example.com"), "inbox/food")
