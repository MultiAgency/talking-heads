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
        self._free_used = {}
        self._paid_fallback = {}
        self._bulk_fallback = {}

    def spend_paid(self, account_id, units):
        try:
            return self.ledger.take(account_id, units, self.paid_limit)
        except ConnectionError:
            used = self._paid_fallback.get(account_id, 0)
            if used + units > self.paid_limit:
                raise Refused("quota exceeded")
            self._paid_fallback[account_id] = used + units
            return used + units

    def spend_paid_bulk(self, account_id, units):
        try:
            return self.ledger.take(account_id, units, self.paid_limit)
        except ConnectionError:
            used = self._bulk_fallback.get(account_id, 0)
            if used + units > self.paid_limit:
                raise Refused("quota exceeded")
            self._bulk_fallback[account_id] = used + units
            return used + units

    def spend_free(self, account_id, units):
        try:
            return self.ledger.take(account_id, units, self.free_limit)
        except ConnectionError:
            raise Refused("free quota unavailable")
