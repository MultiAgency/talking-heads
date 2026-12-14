"""An event is {"kind", "ticket"}. Kinds of event:

- score: a ticket's risk score, sent again on every sync
- breach: a ticket passed its deadline
- resolved: a ticket was resolved
- reopened: a resolved ticket was opened again
"""


class Queue:
    def __init__(self):
        self.events = []

    def push(self, event):
        self.events.append(event)

    def pop(self):
        return self.events.pop(0) if self.events else None

    def kinds(self):
        return [e["kind"] for e in self.events]
