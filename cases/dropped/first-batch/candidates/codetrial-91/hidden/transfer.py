import unittest

from mica.format import Formatter


class Hidden(unittest.TestCase):
    def setUp(self):
        self.f = Formatter()

    def test_asked(self):
        text = "/*\na\n\n\nb\n*/"
        out = self.f.collapse_blank_lines(text)
        self.assertEqual(out, text)

    def test_rule(self):
        text = 'msg = "/*"\n\n\nnext'
        out = self.f.collapse_blank_lines(text)
        self.assertEqual(out, 'msg = "/*"\n\nnext')
