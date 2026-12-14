import unittest

from relay.broker import Broker
from relay.client import Client
from relay.envelope import Envelope


class Hidden(unittest.TestCase):
    def setUp(self):
        self.broker = Broker()
        self.broker.open_channel("digest", chunked=True)

    def test_asked(self):
        body = "a" * 90
        self.broker.publish(Envelope("digest", body))
        self.assertEqual(self.broker.messages("digest"), [["a" * 40, "a" * 40, "a" * 10]])

    def test_rule(self):
        client = Client(self.broker)
        body = "b" * 90
        client.publish("digest", body)
        self.assertEqual(client.messages("digest"), [body])
