import unittest

from sheet import Sheet


class Hidden(unittest.TestCase):
    def setUp(self):
        self.sheet = Sheet()

    def test_asked(self):
        var = self.sheet.add_constant("Rate", "0.2")
        self.assertEqual(var.label, "Rate")
        self.assertEqual(var.value, "0.2")
        self.assertIn(var, self.sheet.list_variables())
        self.assertIs(self.sheet.get("Rate"), var)

    def test_rule(self):
        var = self.sheet.add_constant("Monthly Rate", "0.2")
        self.assertNotEqual(var.key, "monthly_rate")
        self.assertNotIn("monthly", var.key.lower())
