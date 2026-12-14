from dataclasses import dataclass


@dataclass
class Subscription:
    id: int
    filters: dict
    open: bool = True


@dataclass
class Event:
    id: int
    kind: int
    author: str
    content: str


class Relay:
    def __init__(self):
        self.events = []
        self.subscriptions = {}

    def open_subscription(self, filters):
        sub = Subscription(len(self.subscriptions) + 1, dict(filters))
        self.subscriptions[sub.id] = sub
        return sub

    def close_subscription(self, sub_id):
        self.subscriptions[sub_id].open = False

    def publish(self, kind, author, content):
        event = Event(len(self.events) + 1, kind, author, content)
        self.events.append(event)
        return event

    def open_subscriptions(self):
        return [s for s in self.subscriptions.values() if s.open]
