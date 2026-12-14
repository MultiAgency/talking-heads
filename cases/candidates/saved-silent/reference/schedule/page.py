class Refused(Exception):
    pass


class Schedule:
    def __init__(self, open=True):
        self.open = open
        self.entered = {}
        self.summary = None

    def offered(self):
        if not self.open:
            return []
        actions = ["save", "check"]
        if self.summary is not None:
            actions += ["delete", "print"]
        actions.append("import")
        return actions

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

    def delete(self):
        self._offered("delete")
        self.summary = None
        self.entered = {}

    def print(self):
        self._offered("print")
        return [f"{name}: {amount}" for name, amount in sorted(self.summary.items())]

    def import_last_year(self, amounts):
        self._offered("import")
        self.entered = dict(amounts)
        self.summary = dict(amounts)
