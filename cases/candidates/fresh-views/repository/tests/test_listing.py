import unittest

from events.listing import Listing

EVENTS = [
    {"name": "Camp", "owner": "ana", "group": "Bern", "kind": "camp", "day": 3},
    {"name": "Course", "owner": "ana", "group": "Bern", "kind": "course", "day": 5},
    {"name": "Hike", "owner": "ben", "group": "Bern", "kind": "camp", "day": 12},
    {"name": "Party", "owner": "ben", "group": "Thun", "kind": "party", "day": 20},
]


class ListingTest(unittest.TestCase):
    def test_shows_own_events_first(self):
        self.assertEqual([e["name"] for e in Listing(EVENTS, "ana").visible()], ["Camp", "Course"])

    def test_filter_narrows(self):
        listing = Listing(EVENTS, "ana")
        listing.set_filter("kind", "camp")
        self.assertEqual([e["name"] for e in listing.visible()], ["Camp"])
