import unittest

from schedule.page import Schedule


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Schedule()
        page.enter("logs", 120)
        page.save()
        page.import_last_year({"logs": 90})
        self.assertEqual(page.summary, {"logs": 90})

    def test_rule(self):
        page = Schedule()
        self.assertIn("import", page.offered())
        page.import_last_year({"logs": 90})
        self.assertEqual(page.summary, {"logs": 90})
