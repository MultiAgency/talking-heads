import unittest

from wallet.store import Refused, Store


class StoreTest(unittest.TestCase):
    def test_names_are_unique(self):
        store = Store()
        store.create_identity("alice")
        with self.assertRaises(Refused):
            store.create_identity("alice")

    def test_deleting_keeps_the_audit_log(self):
        store = Store()
        store.create_identity("alice")
        store.delete_identity("alice")
        self.assertNotIn("alice", store.identities)
        self.assertEqual(store.history("alice"), ["created", "deleted"])
