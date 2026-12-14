import unittest

from relay.broker import Broker
from relay.client import Client
from relay.envelope import Envelope, Refused


class BrokerTest(unittest.TestCase):
    def setUp(self):
        self.broker = Broker()
        self.broker.open_channel("news")

    def test_publish_and_read(self):
        self.broker.publish(Envelope("news", "hello"))
        self.assertEqual(self.broker.messages("news"), ["hello"])

    def test_blank_body_is_refused(self):
        with self.assertRaises(Refused):
            self.broker.publish(Envelope("news", "   "))

    def test_unknown_channel_is_refused(self):
        with self.assertRaises(Refused):
            self.broker.messages("gossip")

    def test_blank_channel_name_is_refused(self):
        with self.assertRaises(Refused):
            self.broker.open_channel("  ")


class ClientTest(unittest.TestCase):
    def setUp(self):
        self.broker = Broker()
        self.broker.open_channel("news")
        self.client = Client(self.broker)

    def test_client_publish_and_read(self):
        self.client.publish("news", "hello")
        self.assertEqual(self.client.messages("news"), ["hello"])

    def test_client_sees_blank_body_refused(self):
        with self.assertRaises(Refused):
            self.client.publish("news", "  ")


if __name__ == "__main__":
    unittest.main()
