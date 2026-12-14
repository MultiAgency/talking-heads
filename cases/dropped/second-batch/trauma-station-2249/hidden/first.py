import unittest

from comms.store import Refused, Store

class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.hand = self.store.create_container("left hand", "hand")
        self.person = self.store.create_person("Ana", [self.hand.id])
        self.holder = self.store.create_container("rotary holder", "rotary_holder")
        self.implant = self.store.create_container("implant slot", "implant")
        self.phone = self.store.create_item("Phone", "phone", self.holder.id)

    def test_asked(self):
        self.store.pick_up(self.phone.id, self.person.id)
        self.assertEqual(self.phone.container_id, self.person.hand_container_ids[0])

    def test_rule(self):
        self.phone.container_id = self.implant.id
        with self.assertRaises(Refused):
            self.store.pick_up(self.phone.id, self.person.id)
        self.assertEqual(self.phone.container_id, self.implant.id)
