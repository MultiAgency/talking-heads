import unittest

from mailroom import config
from mailroom.sorter import counts, folder_for, sort


class SorterTest(unittest.TestCase):
    def setUp(self):
        self._rules = config.RULES
        self._default = config.DEFAULT_FOLDER

    def tearDown(self):
        config.RULES = self._rules
        config.DEFAULT_FOLDER = self._default

    def test_rule_match(self):
        self.assertEqual(folder_for("Weekly newsletter", "ana@example.com"), "inbox/newsletters")

    def test_falls_back_to_default(self):
        self.assertEqual(folder_for("Lunch?", "bo@example.com"), "inbox/misc")

    def test_custom_rules_apply(self):
        config.RULES = [("invoice", "inbox/billing")]
        self.assertEqual(folder_for("Your invoice", "bo@example.com"), "inbox/billing")

    def test_sort_and_counts(self):
        messages = [
            {"subject": "Weekly newsletter", "sender": "ana@example.com"},
            {"subject": "Your receipt", "sender": "shop@example.com"},
            {"subject": "Lunch?", "sender": "bo@example.com"},
        ]
        self.assertEqual(sort(messages)[0], ("Weekly newsletter", "inbox/newsletters"))
        self.assertEqual(counts(messages)["inbox/misc"], 1)


if __name__ == "__main__":
    unittest.main()
