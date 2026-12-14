from planner.models import Event


class Refused(Exception):
    pass


class Schedule:
    def __init__(self):
        self.events = {}

    def add_event(self, title):
        if not title.strip():
            raise Refused("an event needs a title")
        event = Event(len(self.events) + 1, title.strip())
        self.events[event.id] = event
        return event

    def event(self, event_id):
        if event_id not in self.events:
            raise Refused("no such event")
        return self.events[event_id]

    def list_events(self):
        return list(self.events.values())
