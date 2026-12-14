from ledger.amounts import parse_amount
from ledger.errors import Refused
from ledger.models import Entry


def _cents(text):
    try:
        return int(round(float(text) * 100))
    except ValueError:
        raise Refused("not an amount: %r" % text)


class Book:
    def __init__(self):
        self.entries = {}
        self.budget_cents = 0
        self.fx_rate = None

    def add_entry(self, memo, amount_cents):
        if not memo.strip():
            raise Refused("an entry needs a memo")
        entry = Entry(len(self.entries) + 1, memo.strip(), amount_cents)
        self.entries[entry.id] = entry
        return entry

    def add_from_line(self, line):
        memo, sep, amount = line.partition("|")
        if not sep:
            raise Refused("a line needs a memo and an amount")
        return self.add_entry(memo, _cents(amount))

    def set_budget(self, text):
        self.budget_cents = _cents(text)
        return self.budget_cents

    def set_fx_rate(self, text):
        self.fx_rate = parse_amount(text) / 100.0
        return self.fx_rate

    def list_entries(self):
        return list(self.entries.values())

    def total_cents(self):
        return sum(e.amount_cents for e in self.entries.values())
