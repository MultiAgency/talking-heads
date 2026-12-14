import unittest

from planner.schedule import Refused, Schedule


class ScheduleTest(unittest.TestCase):
    def setUp(self):
        self.schedule = Schedule()
        self.event = self.schedule.add_event("Standup")

    def test_add_and_list_events(self):
        self.assertEqual([e.title for e in self.schedule.list_events()], ["Standup"])

    def test_blank_title_is_refused(self):
        with self.assertRaises(Refused):
            self.schedule.add_event("  ")

    def test_event_lookup(self):
        self.assertIs(self.schedule.event(self.event.id), self.event)

    def test_unknown_event_is_refused(self):
        with self.assertRaises(Refused):
            self.schedule.event(99)


if __name__ == "__main__":
    unittest.main()
