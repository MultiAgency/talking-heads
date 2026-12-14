import unittest

from tracker.store import Refused, Store


class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.a = self.store.create_project("Launch", "ana")
        self.b = self.store.create_project("Support", "ana")

    def test_asked(self):
        item = self.store.add_item(self.a.id, "Answer tickets")
        self.store.move_item(item.id, self.b.id)
        self.assertEqual([i.title for i in self.store.list_items(self.b.id)], ["Answer tickets"])
        self.assertEqual(self.store.list_items(self.a.id), [])

    def test_rule(self):
        out = self.store.add_item(self.a.id, "Old work")
        into = self.store.add_item(self.b.id, "New work")
        self.store.archive_project(self.a.id)
        with self.assertRaises(Refused):
            self.store.move_item(out.id, self.b.id)
        with self.assertRaises(Refused):
            self.store.move_item(into.id, self.a.id)
        self.assertEqual(out.project_id, self.a.id)
        self.assertEqual(into.project_id, self.b.id)
