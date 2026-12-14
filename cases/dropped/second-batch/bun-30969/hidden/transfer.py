import unittest

from tinydsl.parser import Parser


class Hidden(unittest.TestCase):
    def test_asked(self):
        parser = Parser("42; rest")
        self.assertEqual(parser.try_number(), 42)

    def test_rule(self):
        parser = Parser("42 rest")
        start = parser.scanner.pos
        self.assertIsNone(parser.try_number())
        self.assertEqual(parser.scanner.pos, start)
