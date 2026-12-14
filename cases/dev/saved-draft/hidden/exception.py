import unittest

from schedule.page import Schedule


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Schedule()
        page.enter("logs", 120)
        page.save()
        page.enter("fuel", 30)
        page.delete_draft()
        self.assertEqual((page.entered, page.summary), ({}, {"logs": 120}))

    def test_rule(self):
        page = Schedule()
        page.enter("logs", 120)
        self.assertIn("delete draft", page.offered())
        page.delete_draft()
        self.assertEqual(page.entered, {})
