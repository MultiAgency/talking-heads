import unittest

from mica.format import Formatter


class Hidden(unittest.TestCase):
    def setUp(self):
        self.f = Formatter()

    def test_asked(self):
        text = "if x {\n/*\n}\n*/\nrun\n}"
        out = self.f.format(text)
        self.assertEqual(out, "if x {\n/*\n}\n*/\n    run\n}")

    def test_rule(self):
        text = 'if x {\nmsg = "/*"\nrun\n}'
        out = self.f.format(text)
        self.assertEqual(out, 'if x {\n    msg = "/*"\n    run\n}')
