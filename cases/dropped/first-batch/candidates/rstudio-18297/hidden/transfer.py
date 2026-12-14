import unittest

from library.catalog import Catalog


class Hidden(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()

    def test_asked(self):
        self.catalog.add_member("Zoe", "Adams")
        self.catalog.add_member("Amy", "Brown")
        self.assertEqual([m.name for m in self.catalog.sorted_members()], ["Zoe", "Amy"])

    def test_rule(self):
        self.catalog.add_member("Nina")
        self.catalog.add_member("Zoe", "Adams")
        self.catalog.add_member("Amy", "Brown")
        self.assertEqual([m.name for m in self.catalog.sorted_members()], ["Nina", "Zoe", "Amy"])
