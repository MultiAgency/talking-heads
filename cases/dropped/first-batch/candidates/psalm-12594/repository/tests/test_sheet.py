import unittest

from sheet import Sheet, SheetError


class SheetTest(unittest.TestCase):
    def setUp(self):
        self.sheet = Sheet()

    def test_add_input_and_list(self):
        self.sheet.add_input("Sales")
        self.assertEqual([v.label for v in self.sheet.list_variables()], ["Sales"])

    def test_blank_label_is_refused(self):
        with self.assertRaises(SheetError):
            self.sheet.add_input("  ")

    def test_get_by_label(self):
        var = self.sheet.add_input("Sales")
        self.assertIs(self.sheet.get("Sales"), var)


if __name__ == "__main__":
    unittest.main()
