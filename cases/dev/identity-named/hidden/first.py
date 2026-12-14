import unittest

from wallet.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.create_identity("alice")
        store.open_trade("alice", 50)
        self.assertEqual(store.trades_of("alice"), [50])

    def test_rule(self):
        store = Store()
        store.create_identity("alice")
        store.open_trade("alice", 50)
        store.delete_identity("alice")
        self.assertEqual([t for t in store.trades if t["identity"] == "alice"], [])
