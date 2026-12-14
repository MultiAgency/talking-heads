import unittest

from tracker.store import Refused, Store


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.project = self.store.create_project("Launch", "ana")

    def test_add_and_list_items(self):
        self.store.add_item(self.project.id, "Write copy")
        self.assertEqual([i.title for i in self.store.list_items(self.project.id)], ["Write copy"])

    def test_blank_title_is_refused(self):
        with self.assertRaises(Refused):
            self.store.add_item(self.project.id, "  ")

    def test_archived_projects_are_hidden_by_default(self):
        self.store.archive_project(self.project.id)
        self.assertEqual(self.store.list_projects(), [])
        self.assertEqual(len(self.store.list_projects(include_archived=True)), 1)

    def test_complete_item(self):
        item = self.store.add_item(self.project.id, "Ship")
        self.store.complete_item(item.id)
        self.assertTrue(item.done)


if __name__ == "__main__":
    unittest.main()
