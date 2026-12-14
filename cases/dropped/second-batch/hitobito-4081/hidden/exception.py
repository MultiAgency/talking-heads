import unittest
from datetime import date

from planner.schedule import Schedule


class Hidden(unittest.TestCase):
    def setUp(self):
        self.schedule = Schedule()
        self.event = self.schedule.add_event("Drop-in")

    def test_asked(self):
        day = date(2024, 6, 1)
        self.event.set_ongoing(day)
        self.assertEqual(self.event.dates[0].start_at, day)

    def test_rule(self):
        self.event.set_ongoing(date(2024, 6, 1))
        self.assertIsNone(self.event.finish_at)
