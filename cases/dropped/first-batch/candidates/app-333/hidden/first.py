import unittest

from ripple.client import Client
from ripple.relay import Relay


class Hidden(unittest.TestCase):
    def setUp(self):
        self.relay = Relay()
        self.client = Client(self.relay, "master-key", alias="anon")

    def test_asked(self):
        self.relay.publish(1, "bob", "re:7:hello")
        replies = self.client.join_thread(7, limit=1)
        self.assertEqual(replies, ["re:7:hello"])
        self.assertTrue(any(e.kind == 14 for e in self.relay.events))

    def test_rule(self):
        self.client.join_thread(7)
        self.assertEqual(self.relay.open_subscriptions(), [])
        self.assertEqual([e for e in self.relay.events if e.author == "master-key"], [])
