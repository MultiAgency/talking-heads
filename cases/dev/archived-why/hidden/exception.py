import unittest

from tracker.store import Store


class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.project = self.store.create_project("Launch", "ana")

    def test_asked(self):
        self.store.set_closing_note(self.project.id, "Copy is final; ask Ben about the press list.")
        self.assertEqual(self.project.closing_note, "Copy is final; ask Ben about the press list.")

    def test_rule(self):
        self.store.archive_project(self.project.id)
        self.store.set_closing_note(self.project.id, "Wrapped up in March.")
        self.assertEqual(self.project.closing_note, "Wrapped up in March.")
