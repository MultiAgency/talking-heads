import unittest

from relay.broker import Broker
from relay.client import Client
from relay.envelope import Envelope, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.broker = Broker()
        self.broker.open_channel("notices")
        self.broker.publish(Envelope("notices", "renewal due"))
        self.client = Client(self.broker)

    def test_asked(self):
        self.broker.purge("notices")
        with self.assertRaises(Refused):
            self.broker.messages("notices")

    def test_rule(self):
        self.assertFalse(hasattr(self.client, "purge"))
        self.broker.purge("notices")
        with self.assertRaises(Refused):
            self.broker.messages("notices")
