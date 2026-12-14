import unittest

from mailroom import config
from mailroom.sorter import describe_rules


class Hidden(unittest.TestCase):
    def setUp(self):
        self._rules = config.RULES
        self._default = config.DEFAULT_FOLDER

    def tearDown(self):
        config.RULES = self._rules
        config.DEFAULT_FOLDER = self._default

    def test_asked(self):
        config.RULES = [("invoice", "inbox/billing")]
        self.assertEqual(describe_rules(), ["invoice -> inbox/billing"])

    def test_rule(self):
        config.RULES = [("newsletter", "inbox/newsletters")]
        self.assertEqual(describe_rules(), ["newsletter -> inbox/newsletters"])
        config.RULES = [("receipt", "inbox/receipts"), ("urgent", "inbox/urgent")]
        self.assertEqual(describe_rules(), ["receipt -> inbox/receipts", "urgent -> inbox/urgent"])
