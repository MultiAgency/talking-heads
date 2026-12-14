import unittest

from wallet.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.create_identity("alice")
        store.send("alice", "paid")
        self.assertEqual(store.messages_of("alice"), ["paid"])

    def test_rule(self):
        store = Store()
        store.create_identity("alice")
        store.send("alice", "paid")
        store.delete_identity("alice")
        self.assertEqual([m for m in store.messages if m["identity"] == "alice"], [])
