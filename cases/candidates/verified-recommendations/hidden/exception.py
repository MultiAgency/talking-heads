import unittest

from advisor.catalog import Catalog


class Hidden(unittest.TestCase):
    def test_asked(self):
        catalog = Catalog()
        catalog.add("Seed A", "ALLOWED", verified=True)
        catalog.add("Dust", "BANNED", verified=True)
        catalog.add("Spray", "RESTRICTED", verified=True)
        self.assertEqual(catalog.warnings(), ["Dust", "Spray"])

    def test_rule(self):
        catalog = Catalog()
        catalog.add("Dust", "BANNED")
        self.assertEqual(catalog.warnings(), ["Dust"])
