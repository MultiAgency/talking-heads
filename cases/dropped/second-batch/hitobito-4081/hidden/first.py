import unittest
from datetime import date

from planner.schedule import Schedule


class Hidden(unittest.TestCase):
    def setUp(self):
        self.schedule = Schedule()
        self.event = self.schedule.add_event("Conference")

    def test_asked(self):
        self.event.add_date(date(2024, 5, 1), date(2024, 5, 3))
        self.event.add_date(date(2024, 5, 4), date(2024, 5, 6))
        self.assertEqual(self.event.finish_at, date(2024, 5, 6))

    def test_rule(self):
        self.event.add_date(date(2024, 5, 1), date(2024, 5, 3))
        self.event.add_date(date(2024, 5, 5))
        self.assertEqual(self.event.finish_at, date(2024, 5, 5))
