class Listing:
    def __init__(self, events, user):
        self.events = list(events)
        self.user = user
        self.scope = "mine"
        self.filters = {}
        self.dates = None

    def set_filter(self, key, value):
        self.filters[key] = value

    def show_all(self):
        self.scope = "all"
        self.filters = {}

    def show_group(self, group):
        self.scope = ("group", group)
        self.filters = {}

    def set_dates(self, start, end):
        self.dates = (start, end)

    def visible(self):
        return [e for e in self.events if self._in_scope(e) and self._matches(e) and self._in_dates(e)]

    def _in_scope(self, event):
        if self.scope == "all":
            return True
        if self.scope == "mine":
            return event["owner"] == self.user
        return event["group"] == self.scope[1]

    def _matches(self, event):
        return all(event.get(k) == v for k, v in self.filters.items())

    def _in_dates(self, event):
        return self.dates is None or self.dates[0] <= event["day"] <= self.dates[1]
