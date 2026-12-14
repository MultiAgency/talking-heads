import unittest

from schedule.page import Refused, Schedule


class PageTest(unittest.TestCase):
    def test_saving_keeps_the_amounts(self):
        page = Schedule()
        page.enter("logs", 120)
        page.save()
        self.assertEqual(page.summary, {"logs": 120})

    def test_a_closed_schedule_offers_nothing(self):
        page = Schedule(open=False)
        self.assertEqual(page.offered(), [])
        with self.assertRaises(Refused):
            page.save()
