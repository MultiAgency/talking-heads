import unittest
from pagesmith.page import Page


class PageTest(unittest.TestCase):
    def test_render_empty(self):
        page = Page("Hello")
        self.assertEqual(
            page.render(),
            "<!DOCTYPE html><html><head><title>Hello</title></head><body></body></html>",
        )

    def test_add_style(self):
        page = Page("Hello")
        page.add_style("body { color: red; }")
        self.assertIn("<style>body { color: red; }</style>", page.head)

    def test_add_script_goes_to_body(self):
        page = Page("Hello")
        page.add_script("app.js")
        self.assertIn('<script src="app.js"></script>', page.body)
        self.assertEqual(page.head, [])

    def test_add_body(self):
        page = Page("Hello")
        page.add_body("<p>Hi</p>")
        self.assertEqual(
            page.render(),
            "<!DOCTYPE html><html><head><title>Hello</title></head><body><p>Hi</p></body></html>",
        )


if __name__ == "__main__":
    unittest.main()
