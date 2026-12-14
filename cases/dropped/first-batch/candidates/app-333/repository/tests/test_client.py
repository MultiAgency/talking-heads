import unittest

from ripple.client import Client
from ripple.relay import Relay


class ClientTest(unittest.TestCase):
    def setUp(self):
        self.relay = Relay()
        self.client = Client(self.relay, "master-key", alias="anon")

    def test_private_note_uses_alias(self):
        event = self.client.note("hello")
        self.assertEqual(event.author, "anon")

    def test_public_note_uses_identity(self):
        self.client.set_private(False)
        event = self.client.note("hello")
        self.assertEqual(event.author, "master-key")

    def test_open_subscription_can_be_closed(self):
        sub = self.relay.open_subscription({"k": "v"})
        self.assertEqual(len(self.relay.open_subscriptions()), 1)
        self.relay.close_subscription(sub.id)
        self.assertEqual(self.relay.open_subscriptions(), [])


if __name__ == "__main__":
    unittest.main()
