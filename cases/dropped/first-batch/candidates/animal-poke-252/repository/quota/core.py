class Refused(Exception):
    pass


class SharedLedger:
    def __init__(self):
        self.used = {}
        self.down = False

    def take(self, account_id, units, limit):
        if self.down:
            raise ConnectionError("ledger unreachable")
        used = self.used.get(account_id, 0)
        if used + units > limit:
            raise Refused("quota exceeded")
        self.used[account_id] = used + units
        return self.used[account_id]


class Guard:
    def __init__(self, ledger, paid_limit=100, free_limit=10):
        self.ledger = ledger
        self.paid_limit = paid_limit
        self.free_limit = free_limit
