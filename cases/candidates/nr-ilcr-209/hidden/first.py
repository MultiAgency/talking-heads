import unittest

from rebates.ledger import Ledger, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()

    def test_asked(self):
        claim = self.ledger.create_claim('Pat', 'ana', '12.50', '10.00')
        self.assertEqual(str(claim.cost), '12.50')
        self.assertEqual(str(claim.nar), '10.00')

    def test_rule(self):
        claim = self.ledger.create_claim('Pat', 'ana', '1,000.00', '2,500.50')
        self.assertEqual(str(claim.cost), '1000.00')
        self.assertEqual(str(claim.nar), '2500.50')
        with self.assertRaises(Refused):
            self.ledger.create_claim('Pat', 'ana', '1e2', '10')
