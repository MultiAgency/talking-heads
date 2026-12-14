import unittest

from devices.store import Refused, Store


class StoreTest(unittest.TestCase):
    def test_reports_are_read_back(self):
        store = Store()
        store.register("d-1")
        store.report("d-1", "crash on start")
        self.assertEqual(store.reports_for("d-1"), ["crash on start"])

    def test_unknown_device_is_refused(self):
        with self.assertRaises(Refused):
            Store().report("d-9", "crash")
