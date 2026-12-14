import unittest

from tinydsl.parser import Parser
from tinydsl.scanner import ParseError


class Hidden(unittest.TestCase):
    def test_asked(self):
        parser = Parser("enabled=1")
        self.assertEqual(parser.parse_flag(), ("enabled", True))

    def test_rule(self):
        parser = Parser("enabled=2")
        with self.assertRaises(ParseError) as caught:
            parser.parse_flag()
        self.assertEqual(caught.exception.position, 8)
