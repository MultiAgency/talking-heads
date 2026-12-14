import unittest
from datetime import date

from planner.schedule import Schedule


class Hidden(unittest.TestCase):
    def setUp(self):
        self.schedule = Schedule()
        self.event = self.schedule.add_event("Conference")

    def test_asked(self):
        day = date(2024, 5, 5)
        self.event.add_date(day, date(2024, 5, 7))
        part = self.event.clear_finish(day)
        self.assertIsNone(part.finish_at)
        self.assertIsNone(self.event.dates[0].finish_at)

    def test_rule(self):
        self.event.add_date(date(2024, 5, 1), date(2024, 5, 3))
        self.event.add_date(date(2024, 5, 5), date(2024, 5, 7))
        self.event.clear_finish(date(2024, 5, 5))
        self.assertEqual(self.event.finish_at, date(2024, 5, 5))
