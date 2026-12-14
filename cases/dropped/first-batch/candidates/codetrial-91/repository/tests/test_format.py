import unittest

from mica.format import Formatter


class FormatterTest(unittest.TestCase):
    def setUp(self):
        self.f = Formatter()

    def test_indents_braced_blocks(self):
        self.assertEqual(self.f.format("if x {\nrun\n}"), "if x {\n    run\n}")

    def test_collapses_blank_lines(self):
        self.assertEqual(self.f.collapse_blank_lines("a\n\n\nb"), "a\n\nb")


if __name__ == "__main__":
    unittest.main()
