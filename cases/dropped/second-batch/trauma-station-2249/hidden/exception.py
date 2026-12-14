import unittest

from comms.store import Refused, Store

class Hidden(unittest.TestCase):
    def setUp(self):
        self.store = Store()
        self.hand = self.store.create_container("left hand", "hand")
        self.person = self.store.create_person("Ana", [self.hand.id])
        self.dock = self.store.create_container("charging dock", "charging_dock")
        self.radio = self.store.create_item("Radio", "radio", self.hand.id)

    def test_asked(self):
        self.store.pick_up_radio(self.radio.id, self.person.id)
        self.assertEqual(self.radio.container_id, self.person.hand_container_ids[0])

    def test_rule(self):
        self.radio.container_id = self.dock.id
        self.store.pick_up_radio(self.radio.id, self.person.id)
        self.assertEqual(self.radio.container_id, self.person.hand_container_ids[0])
