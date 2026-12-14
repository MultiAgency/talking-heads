import unittest

from library.catalog import Catalog


class Hidden(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()

    def test_asked(self):
        book = self.catalog.add_book("Dune", "Frank Herbert", "Deluxe Edition")
        self.assertEqual(book.display_title(), "Dune — Deluxe Edition")

    def test_rule(self):
        book = self.catalog.add_book("Dune", "Frank Herbert")
        self.assertEqual(book.display_title(), "Dune")
