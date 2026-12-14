import unittest

from ripple.client import Client
from ripple.relay import Relay


class Hidden(unittest.TestCase):
    def setUp(self):
        self.relay = Relay()
        self.client = Client(self.relay, "master-key", alias="anon")

    def test_asked(self):
        event = self.client.publish_profile("ana")
        self.assertEqual(event.author, "anon")
        self.assertEqual(event.kind, 0)

    def test_rule(self):
        self.client.set_private(False)
        event = self.client.publish_profile("ana")
        self.assertEqual(event.author, "master-key")
