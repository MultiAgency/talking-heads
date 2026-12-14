import unittest

from sheet import Sheet


class Hidden(unittest.TestCase):
    def setUp(self):
        self.sheet = Sheet()

    def test_asked(self):
        var = self.sheet.add_internal("Helper")
        self.assertIn(var, self.sheet.debug_variables())
        self.assertNotIn(var, self.sheet.list_variables())

    def test_rule(self):
        var = self.sheet.add_internal("Monthly Helper")
        self.assertEqual(var.key, "monthly_helper")
