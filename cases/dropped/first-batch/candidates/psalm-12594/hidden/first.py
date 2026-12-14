import unittest

from sheet import Sheet


class Hidden(unittest.TestCase):
    def setUp(self):
        self.sheet = Sheet()

    def test_asked(self):
        var = self.sheet.add_computed("Total", "a + b")
        self.assertEqual(var.label, "Total")
        self.assertEqual(var.expression, "a + b")
        self.assertIn(var, self.sheet.list_variables())
        self.assertIs(self.sheet.get("Total"), var)

    def test_rule(self):
        var = self.sheet.add_computed("Total Sales", "a + b")
        self.assertNotEqual(var.key, "total_sales")
        self.assertNotIn("total", var.key.lower())
