import unittest

from devices.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.register("d-1")
        store.buy("d-1", "pro plan")
        store.delete("d-1")
        self.assertEqual([r["item"] for r in store.receipts], ["pro plan"])

    def test_rule(self):
        store = Store()
        store.register("d-1")
        store.buy("d-1", "pro plan")
        store.delete("d-1")
        self.assertEqual(len(store.receipts), 1)
        self.assertNotEqual(store.receipts[0]["device_id"], "d-1")
