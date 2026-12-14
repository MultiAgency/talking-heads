import unittest

from rebates.ledger import Ledger, Refused


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.ledger = Ledger()
        self.claim = self.ledger.create_claim('Winter promo', 'ana')

    def test_create_and_list_claims(self):
        self.assertEqual([c.name for c in self.ledger.list_claims()], ['Winter promo'])

    def test_blank_name_is_refused(self):
        with self.assertRaises(Refused):
            self.ledger.create_claim('  ', 'ana')

    def test_closed_claims_are_hidden_by_default(self):
        self.ledger.close_claim(self.claim.id)
        self.assertEqual(self.ledger.list_claims(), [])
        self.assertEqual(len(self.ledger.list_claims(include_closed=True)), 1)

    def test_close_claim(self):
        self.ledger.close_claim(self.claim.id)
        self.assertTrue(self.claim.closed)


if __name__ == '__main__':
    unittest.main()
