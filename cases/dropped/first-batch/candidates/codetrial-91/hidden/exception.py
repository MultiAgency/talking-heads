import unittest

from mica.format import Formatter


class Hidden(unittest.TestCase):
    def setUp(self):
        self.f = Formatter()

    def test_asked(self):
        self.assertEqual(self.f.code_length("abc"), 3)

    def test_rule(self):
        self.assertEqual(self.f.code_length("/*x*/abc"), 3)
