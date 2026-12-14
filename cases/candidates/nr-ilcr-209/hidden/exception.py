import unittest

from rebates.ledger import Ledger


class Hidden(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()
        self.claim = self.ledger.create_claim('Pat', 'ana')

    def test_asked(self):
        self.ledger.set_scale(self.claim.id, '2.5')
        self.assertEqual(str(self.claim.scale), '2.5')

    def test_rule(self):
        self.ledger.set_scale(self.claim.id, '1e3')
        self.assertEqual(float(self.claim.scale), 1000.0)
        self.ledger.set_scale(self.claim.id, '0x10')
        self.assertEqual(float(self.claim.scale), 16.0)
