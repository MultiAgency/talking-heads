import unittest
from pagesmith.page import Page


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Page("Test")
        page.use_dark_theme()
        self.assertIn("theme-dark.js", page.render())

    def test_rule(self):
        page = Page("Test")
        page.use_dark_theme()
        self.assertTrue(any("theme-dark.js" in part for part in page.head))
        self.assertFalse(any("theme-dark.js" in part for part in page.body))
