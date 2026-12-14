from ledger.errors import Refused
from ledger.models import Entry


class Book:
    def __init__(self):
        self.entries = {}

    def add_entry(self, memo, amount_cents):
        if not memo.strip():
            raise Refused("an entry needs a memo")
        entry = Entry(len(self.entries) + 1, memo.strip(), amount_cents)
        self.entries[entry.id] = entry
        return entry

    def list_entries(self):
        return list(self.entries.values())

    def total_cents(self):
        return sum(e.amount_cents for e in self.entries.values())
