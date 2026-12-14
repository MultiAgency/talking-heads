import unittest

from mailroom import config
from mailroom.sorter import Sorter


class Hidden(unittest.TestCase):
    def setUp(self):
        self._rules = config.RULES
        self._default = config.DEFAULT_FOLDER

    def tearDown(self):
        config.RULES = self._rules
        config.DEFAULT_FOLDER = self._default

    def test_asked(self):
        config.RULES = [("urgent", "inbox/urgent")]
        view = Sorter()
        self.assertEqual(view.folder_for("Urgent: power cut", "ops@example.com"), "inbox/urgent")
        self.assertEqual(view.rules, [("urgent", "inbox/urgent")])

    def test_rule(self):
        config.RULES = [("newsletter", "inbox/newsletters")]
        view = Sorter()
        config.RULES = [("lunch", "inbox/food")]
        self.assertEqual(view.folder_for("Weekly newsletter", "ana@example.com"), "inbox/newsletters")
        self.assertEqual(view.rules, [("newsletter", "inbox/newsletters")])
