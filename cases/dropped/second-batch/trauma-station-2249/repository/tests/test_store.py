import unittest

from comms.store import Refused, Store

class StoreTest(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.hand = self.store.create_container("left hand", "hand")
        self.person = self.store.create_person("Ana", [self.hand.id])
        self.holder = self.store.create_container("rotary holder", "rotary_holder")
        self.phone = self.store.create_item("Phone", "phone", self.holder.id)

    def test_create_and_list(self):
        self.assertEqual([i.name for i in self.store.list_items(self.holder.id)], ["Phone"])

    def test_unknown_container_refused(self):
        with self.assertRaises(Refused):
            self.store.create_item("X", "phone", 999)

if __name__ == "__main__":
    unittest.main()
