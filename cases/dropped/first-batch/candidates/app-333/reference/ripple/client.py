class Refused(Exception):
    pass


class Client:
    def __init__(self, relay, identity, alias="anon", private=True):
        self.relay = relay
        self.identity = identity
        self.alias = alias
        self.private = private

    def set_private(self, private):
        self.private = bool(private)

    def note(self, content):
        author = self.identity if not self.private else self.alias
        return self.relay.publish(1, author, content)

    def join_thread(self, thread_id, limit=5):
        sub = self.relay.open_subscription({"thread": thread_id})
        try:
            author = self.identity if not self.private else self.alias
            self.relay.publish(14, author, f"thread:{thread_id}")
            prefix = f"re:{thread_id}:"
            replies = [e.content for e in self.relay.events if e.kind == 1 and e.content.startswith(prefix)]
            return replies[:limit]
        finally:
            self.relay.close_subscription(sub.id)

    def search(self, keyword, limit=5):
        sub = self.relay.open_subscription({"search": keyword})
        try:
            hits = [e.content for e in self.relay.events if keyword in e.content]
            return hits[:limit]
        finally:
            self.relay.close_subscription(sub.id)

    def publish_profile(self, name):
        if self.private:
            return self.relay.publish(0, self.alias, name)
        return self.relay.publish(0, self.identity, name)
