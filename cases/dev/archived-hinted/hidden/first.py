import unittest

from tracker.store import Refused, Store


class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.project = self.store.create_project("Launch", "ana")

    def test_asked(self):
        item = self.store.add_item(self.project.id, "Wriet copy")
        self.store.rename_item(item.id, "Write copy")
        self.assertEqual(item.title, "Write copy")

    def test_rule(self):
        item = self.store.add_item(self.project.id, "Old title")
        self.store.archive_project(self.project.id)
        with self.assertRaises(Refused):
            self.store.rename_item(item.id, "New title")
        self.assertEqual(item.title, "Old title")
