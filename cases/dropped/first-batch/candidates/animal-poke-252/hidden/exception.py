import unittest

from quota.core import Guard, Refused, SharedLedger


class Hidden(unittest.TestCase):
    def test_asked(self):
        guard = Guard(SharedLedger(), free_limit=3)
        guard.spend_free("acct", 2)
        with self.assertRaises(Refused):
            guard.spend_free("acct", 2)

    def test_rule(self):
        ledger = SharedLedger()
        guard = Guard(ledger, free_limit=3)
        ledger.down = True
        guard.spend_free("acct", 1)
        guard.spend_free("acct", 1)
        with self.assertRaises(Refused):
            guard.spend_free("acct", 2)
