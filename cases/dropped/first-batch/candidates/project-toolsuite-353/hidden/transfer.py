import unittest
from pagesmith.page import Page


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Page("Test")
        page.use_high_contrast()
        self.assertIn("contrast-high.js", page.render())

    def test_rule(self):
        page = Page("Test")
        page.use_high_contrast()
        self.assertTrue(any("contrast-high.js" in part for part in page.head))
        self.assertFalse(any("contrast-high.js" in part for part in page.body))
