import unittest

from rebates.ledger import Ledger, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()
        self.claim = self.ledger.create_claim('Pat', 'ana')

    def test_asked(self):
        self.ledger.update_amounts(self.claim.id, '12.50', '10.00')
        self.assertEqual(str(self.claim.cost), '12.50')
        self.assertEqual(str(self.claim.nar), '10.00')

    def test_rule(self):
        self.ledger.update_amounts(self.claim.id, '1,000.00', '2,500.50')
        self.assertEqual(str(self.claim.cost), '1000.00')
        self.assertEqual(str(self.claim.nar), '2500.50')
        with self.assertRaises(Refused):
            self.ledger.update_amounts(self.claim.id, '1e2', '10')
