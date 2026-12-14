import unittest

from comms.store import Refused, Store

class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.hand_a = self.store.create_container("left hand A", "hand")
        self.hand_b = self.store.create_container("left hand B", "hand")
        self.person_a = self.store.create_person("Ana", [self.hand_a.id])
        self.person_b = self.store.create_person("Ben", [self.hand_b.id])
        self.holder = self.store.create_container("rotary holder", "rotary_holder")
        self.implant = self.store.create_container("implant slot", "implant")
        self.phone = self.store.create_item("Phone", "phone", self.hand_a.id)

    def test_asked(self):
        self.store.hand_over(self.phone.id, self.person_a.id, self.person_b.id)
        self.assertEqual(self.phone.container_id, self.person_b.hand_container_ids[0])

    def test_rule(self):
        self.phone.container_id = self.implant.id
        with self.assertRaises(Refused):
            self.store.hand_over(self.phone.id, self.person_a.id, self.person_b.id)
        self.assertEqual(self.phone.container_id, self.implant.id)
