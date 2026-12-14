import unittest

from tinydsl.parser import Parser


class Hidden(unittest.TestCase):
    def test_asked(self):
        parser = Parser("count = 12")
        self.assertEqual(parser.try_label(), "count")
        self.assertEqual(parser.parse_number(), 12)

    def test_rule(self):
        parser = Parser("count 12")
        start = parser.scanner.pos
        self.assertIsNone(parser.try_label())
        self.assertEqual(parser.scanner.pos, start)
