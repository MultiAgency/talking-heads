import unittest

from ripple.client import Client
from ripple.relay import Relay


class Hidden(unittest.TestCase):
    def setUp(self):
        self.relay = Relay()
        self.client = Client(self.relay, "master-key", alias="anon")

    def test_asked(self):
        self.relay.publish(1, "bob", "cats and dogs")
        self.assertEqual(self.client.search("cats", limit=1), ["cats and dogs"])

    def test_rule(self):
        self.client.search("cats")
        self.assertEqual(self.relay.open_subscriptions(), [])
