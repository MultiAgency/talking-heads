import unittest

from ledger.book import Book
from ledger.errors import Refused


class BookTest(unittest.TestCase):
    def setUp(self):
        self.book = Book()

    def test_add_and_list(self):
        self.book.add_entry("Coffee", 350)
        self.assertEqual([e.memo for e in self.book.list_entries()], ["Coffee"])

    def test_blank_memo_is_refused(self):
        with self.assertRaises(Refused):
            self.book.add_entry("   ", 100)

    def test_total(self):
        self.book.add_entry("Coffee", 350)
        self.book.add_entry("Lunch", 1250)
        self.assertEqual(self.book.total_cents(), 1600)


if __name__ == "__main__":
    unittest.main()
