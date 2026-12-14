import unittest

from schedule.page import Schedule


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Schedule()
        page.enter("logs", 120)
        page.enter("fuel", 30)
        page.save()
        self.assertIn("print", page.offered())
        self.assertEqual(page.print(), ["fuel: 30", "logs: 120"])

    def test_rule(self):
        self.assertNotIn("print", Schedule().offered())
