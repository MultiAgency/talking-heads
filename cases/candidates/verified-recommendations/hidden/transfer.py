import unittest

from advisor.catalog import Catalog


class Hidden(unittest.TestCase):
    def test_asked(self):
        catalog = Catalog()
        catalog.add("Seed A", "ALLOWED")
        catalog.add("Seed C", "RECOMMENDED", verified=True)
        self.assertEqual(catalog.recommended(), ["Seed C"])

    def test_rule(self):
        catalog = Catalog()
        catalog.add("Seed B", "RECOMMENDED")
        catalog.add("Seed C", "RECOMMENDED", verified=True)
        self.assertEqual(catalog.recommended(), ["Seed C"])
