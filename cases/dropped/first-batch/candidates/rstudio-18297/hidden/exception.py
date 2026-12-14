import unittest

from library.catalog import Catalog, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()

    def test_asked(self):
        book = self.catalog.add_book("Dune", "Frank Herbert", "First")
        self.catalog.set_subtitle(book.id, "Deluxe")
        self.assertEqual(book.subtitle, "Deluxe")
        with self.assertRaises(Refused):
            self.catalog.set_subtitle(book.id, "   ")

    def test_rule(self):
        book = self.catalog.add_book("Dune", "Frank Herbert", "First")
        self.catalog.set_subtitle(book.id, None)
        self.assertIsNone(book.subtitle)
