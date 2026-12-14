import unittest

from ledger.book import Book


class Hidden(unittest.TestCase):
    def setUp(self):
        self.book = Book()

    def test_asked(self):
        self.book.set_fx_rate("1.08")
        self.assertEqual(self.book.fx_rate, 1.08)

    def test_rule(self):
        self.book.set_fx_rate("1.08e0")
        self.assertEqual(self.book.fx_rate, 1.08)
