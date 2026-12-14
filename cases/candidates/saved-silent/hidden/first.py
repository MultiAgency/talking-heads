import unittest

from schedule.page import Schedule


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Schedule()
        page.enter("logs", 120)
        page.save()
        self.assertIn("delete", page.offered())
        page.delete()
        self.assertIsNone(page.summary)

    def test_rule(self):
        self.assertNotIn("delete", Schedule().offered())
