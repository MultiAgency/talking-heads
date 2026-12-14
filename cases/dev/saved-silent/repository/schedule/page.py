class Refused(Exception):
    pass


class Schedule:
    def __init__(self, open=True):
        self.open = open
        self.entered = {}
        self.summary = None

    def offered(self):
        return ["save", "check"] if self.open else []

    def enter(self, name, amount):
        self._offered("save")
        self.entered[name] = amount

    def save(self):
        self._offered("save")
        self.summary = dict(self.entered)

    def check(self):
        self._offered("check")
        return [name for name, amount in self.entered.items() if amount < 0]

    def _offered(self, action):
        if action not in self.offered():
            raise Refused(action + " is not offered")
