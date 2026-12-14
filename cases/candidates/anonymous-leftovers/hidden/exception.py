import unittest

from devices.store import Store


class Hidden(unittest.TestCase):
    def test_asked(self):
        store = Store()
        store.register("d-1")
        store.note("d-1", "call back on Monday")
        self.assertEqual(store.notes_for("d-1"), ["call back on Monday"])

    def test_rule(self):
        store = Store()
        store.register("d-1")
        store.note("d-1", "call back on Monday")
        self.assertEqual(store.notes[0]["device_id"], "d-1")
