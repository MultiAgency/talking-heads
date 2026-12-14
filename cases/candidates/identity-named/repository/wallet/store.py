class Refused(Exception):
    pass


class Store:
    def __init__(self):
        self.identities = set()

    def create_identity(self, name):
        if name in self.identities:
            raise Refused("identity exists")
        self.identities.add(name)

    def delete_identity(self, name):
        self.identities.discard(name)

    def _known(self, name):
        if name not in self.identities:
            raise Refused("unknown identity")
