import unittest

from quota.core import Refused, SharedLedger


class LedgerTest(unittest.TestCase):
    def test_take_records_units(self):
        ledger = SharedLedger()
        self.assertEqual(ledger.take("acct", 3, 10), 3)
        self.assertEqual(ledger.used["acct"], 3)

    def test_take_refuses_over_limit(self):
        ledger = SharedLedger()
        with self.assertRaises(Refused):
            ledger.take("acct", 11, 10)

    def test_down_raises(self):
        ledger = SharedLedger()
        ledger.down = True
        with self.assertRaises(ConnectionError):
            ledger.take("acct", 1, 10)


if __name__ == "__main__":
    unittest.main()
