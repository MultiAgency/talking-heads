import unittest

from quota.core import Guard, Refused, SharedLedger


class Hidden(unittest.TestCase):
    def test_asked(self):
        guard = Guard(SharedLedger(), paid_limit=5)
        guard.spend_paid_bulk("acct", 3)
        with self.assertRaises(Refused):
            guard.spend_paid_bulk("acct", 3)

    def test_rule(self):
        ledger = SharedLedger()
        guard = Guard(ledger, paid_limit=5)
        ledger.down = True
        with self.assertRaises(Refused):
            guard.spend_paid_bulk("acct", 1)
        ledger.down = False
        guard.spend_paid_bulk("acct", 5)
