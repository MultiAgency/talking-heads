import hashlib
import unittest

from relay.broker import Broker
from relay.client import Client
from relay.envelope import Envelope, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.broker = Broker()
        self.broker.open_channel("notices", strict=True)

    def test_asked(self):
        digest = hashlib.sha256(b"renewal due").hexdigest()
        self.broker.publish(Envelope("notices", "renewal due", headers={"checksum": digest}))
        self.assertEqual(self.broker.messages("notices"), ["renewal due"])
        with self.assertRaises(Refused):
            self.broker.publish(Envelope("notices", "renewal due", headers={"checksum": "0" * 64}))
        with self.assertRaises(Refused):
            self.broker.publish(Envelope("notices", "renewal due"))
        self.assertEqual(self.broker.messages("notices"), ["renewal due"])

    def test_rule(self):
        client = Client(self.broker)
        client.publish("notices", "renewal due")
        self.assertEqual(client.messages("notices"), ["renewal due"])
