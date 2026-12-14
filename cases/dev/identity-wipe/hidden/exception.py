import unittest

from wallet.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.create_identity("alice")
        store.set_setting("alice", "language", "es")
        self.assertEqual(store.setting("language"), "es")

    def test_rule(self):
        store = Store()
        store.create_identity("alice")
        store.set_setting("alice", "language", "es")
        store.delete_identity("alice")
        self.assertEqual(store.setting("language"), "es")
