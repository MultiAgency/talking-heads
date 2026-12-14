"""An event is {"kind", "ticket"}. Kinds of event:

- score: a ticket's risk score, sent again on every sync
- breach: a ticket passed its deadline
- resolved: a ticket was resolved
- reopened: a resolved ticket was opened again
"""

REPEATED = {"score"}


class Queue:
    def __init__(self, limit=None):
        self.limit = limit
        self.events = []

    def push(self, event):
        self.events.append(event)
        if self.limit is not None:
            self._shrink(self.limit)

    def trim(self, n):
        self._shrink(n)

    def forget(self, ticket):
        self.events = [e for e in self.events if e["ticket"] != ticket]

    def _shrink(self, n):
        while len(self.events) > n:
            repeated = [i for i, e in enumerate(self.events) if e["kind"] in REPEATED]
            if not repeated:
                return
            del self.events[repeated[0]]

    def pop(self):
        return self.events.pop(0) if self.events else None

    def kinds(self):
        return [e["kind"] for e in self.events]
