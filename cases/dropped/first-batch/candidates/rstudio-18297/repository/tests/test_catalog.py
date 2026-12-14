import unittest

from library.catalog import Catalog, Refused


class CatalogTest(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()

    def test_add_and_list_books(self):
        self.catalog.add_book("Dune", "Frank Herbert", "Deluxe")
        self.assertEqual([b.title for b in self.catalog.list_books()], ["Dune"])

    def test_blank_title_is_refused(self):
        with self.assertRaises(Refused):
            self.catalog.add_book("  ", "Frank Herbert")

    def test_add_member_without_surname(self):
        member = self.catalog.add_member("Nina")
        self.assertIsNone(member.last_name)

    def test_list_members(self):
        self.catalog.add_member("Zoe", "Adams")
        self.catalog.add_member("Amy", "Brown")
        self.assertEqual([m.name for m in self.catalog.list_members()], ["Zoe", "Amy"])


if __name__ == "__main__":
    unittest.main()
