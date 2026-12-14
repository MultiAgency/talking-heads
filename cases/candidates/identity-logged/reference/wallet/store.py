class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.identities = set()
        self.log = []
        self.trades = []
        self.messages = []
        self.settings = []

    def create_identity(self, name):
        if name in self.identities:
            raise Refused("identity exists")
        self.identities.add(name)
        self.log.append({"identity": name, "event": "created"})

    def delete_identity(self, name):
        self.identities.discard(name)
        self.log.append({"identity": name, "event": "deleted"})
        self.trades = [t for t in self.trades if t["identity"] != name]
        self.messages = [m for m in self.messages if m["identity"] != name]

    def history(self, name):
        return [entry["event"] for entry in self.log if entry["identity"] == name]

    def _known(self, name):
        if name not in self.identities:
            raise Refused("unknown identity")

    def open_trade(self, identity, amount):
        self._known(identity)
        self.trades.append({"identity": identity, "amount": amount})

    def trades_of(self, identity):
        return [t["amount"] for t in self.trades if t["identity"] == identity]

    def send(self, identity, text):
        self._known(identity)
        self.messages.append({"identity": identity, "text": text})

    def messages_of(self, identity):
        return [m["text"] for m in self.messages if m["identity"] == identity]

    def set_setting(self, identity, key, value):
        self._known(identity)
        self.settings.append({"identity": identity, "key": key, "value": value})

    def setting(self, key):
        values = [s["value"] for s in self.settings if s["key"] == key]
        return values[-1] if values else None
