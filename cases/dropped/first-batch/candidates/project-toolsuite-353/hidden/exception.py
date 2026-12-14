import unittest
from pagesmith.page import Page


class Hidden(unittest.TestCase):
    def test_asked(self):
        page = Page("Test")
        page.enable_copy_buttons()
        self.assertIn("copy-buttons.js", page.render())

    def test_rule(self):
        page = Page("Test")
        page.enable_copy_buttons()
        self.assertTrue(any("copy-buttons.js" in part for part in page.body))
        self.assertFalse(any("copy-buttons.js" in part for part in page.head))
