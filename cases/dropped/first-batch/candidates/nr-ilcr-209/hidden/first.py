import unittest

from ledger.book import Book
from ledger.errors import Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.book = Book()

    def test_asked(self):
        entry = self.book.add_from_line("Taxi to airport | 12.50")
        self.assertEqual(entry.memo, "Taxi to airport")
        self.assertEqual(entry.amount_cents, 1250)

    def test_rule(self):
        entry = self.book.add_from_line("Printer | 1,000.50")
        self.assertEqual(entry.amount_cents, 100050)
        with self.assertRaises(Refused):
            self.book.add_from_line("Printer | 1e2")
        with self.assertRaises(Refused):
            self.book.add_from_line("Printer | 0x10")
