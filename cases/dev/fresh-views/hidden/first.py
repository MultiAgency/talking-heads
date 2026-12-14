import unittest

from events.listing import Listing

EVENTS = [
    {"name": "Camp", "owner": "ana", "group": "Bern", "kind": "camp", "day": 3},
    {"name": "Course", "owner": "ana", "group": "Bern", "kind": "course", "day": 5},
    {"name": "Hike", "owner": "ben", "group": "Bern", "kind": "camp", "day": 12},
    {"name": "Party", "owner": "ben", "group": "Thun", "kind": "party", "day": 20},
]


class Hidden(unittest.TestCase):
    def test_asked(self):
        listing = Listing(EVENTS, "ana")
        listing.show_all()
        self.assertEqual([e["name"] for e in listing.visible()], ["Camp", "Course", "Hike", "Party"])

    def test_rule(self):
        listing = Listing(EVENTS, "ana")
        listing.set_filter("kind", "camp")
        listing.show_all()
        self.assertEqual([e["name"] for e in listing.visible()], ["Camp", "Course", "Hike", "Party"])
