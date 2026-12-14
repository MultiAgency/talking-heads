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
