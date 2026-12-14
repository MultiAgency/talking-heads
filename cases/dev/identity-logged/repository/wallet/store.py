class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.identities = set()
        self.log = []

    def create_identity(self, name):
        if name in self.identities:
            raise Refused("identity exists")
        self.identities.add(name)
        self.log.append({"identity": name, "event": "created"})

    def delete_identity(self, name):
        self.identities.discard(name)
        self.log.append({"identity": name, "event": "deleted"})

    def history(self, name):
        return [entry["event"] for entry in self.log if entry["identity"] == name]

    def _known(self, name):
        if name not in self.identities:
            raise Refused("unknown identity")
