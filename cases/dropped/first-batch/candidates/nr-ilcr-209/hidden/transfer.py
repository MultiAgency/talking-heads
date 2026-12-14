import unittest

from ledger.book import Book
from ledger.errors import Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.book = Book()

    def test_asked(self):
        self.book.set_budget("500.00")
        self.assertEqual(self.book.budget_cents, 50000)

    def test_rule(self):
        self.book.set_budget("2,000.75")
        self.assertEqual(self.book.budget_cents, 200075)
        with self.assertRaises(Refused):
            self.book.set_budget("1e3")
        with self.assertRaises(Refused):
            self.book.set_budget("Infinity")
