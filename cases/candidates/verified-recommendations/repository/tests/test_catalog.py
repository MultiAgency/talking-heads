import unittest

from advisor.catalog import Catalog, Refused


class CatalogTest(unittest.TestCase):
    def test_unknown_status_is_refused(self):
        with self.assertRaises(Refused):
            Catalog().add("Seed", "GREAT")

    def test_names_are_sorted(self):
        catalog = Catalog()
        catalog.add("Urea", "ALLOWED")
        catalog.add("Ash", "ALLOWED")
        self.assertEqual(catalog.names(), ["Ash", "Urea"])
