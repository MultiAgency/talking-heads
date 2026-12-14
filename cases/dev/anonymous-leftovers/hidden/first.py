import unittest

from devices.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.register("d-1")
        store.report("d-1", "crash on start")
        store.delete("d-1")
        self.assertEqual([r["text"] for r in store.reports], ["crash on start"])

    def test_rule(self):
        store = Store()
        store.register("d-1")
        store.report("d-1", "crash on start")
        store.delete("d-1")
        self.assertEqual(len(store.reports), 1)
        self.assertNotEqual(store.reports[0]["device_id"], "d-1")
