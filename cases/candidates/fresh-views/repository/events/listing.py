class Listing:
    def __init__(self, events, user):
        self.events = list(events)
        self.user = user
        self.scope = "mine"
        self.filters = {}

    def set_filter(self, key, value):
        self.filters[key] = value

    def visible(self):
        return [e for e in self.events if self._in_scope(e) and self._matches(e)]

    def _in_scope(self, event):
        if self.scope == "all":
            return True
        if self.scope == "mine":
            return event["owner"] == self.user
        return event["group"] == self.scope[1]

    def _matches(self, event):
        return all(event.get(k) == v for k, v in self.filters.items())
