import unittest

from tinydsl.parser import Parser
from tinydsl.scanner import ParseError


class ParserTest(unittest.TestCase):
    def test_parse_name(self):
        self.assertEqual(Parser("alpha 1").parse_name(), "alpha")

    def test_parse_number(self):
        self.assertEqual(Parser(" 42").parse_number(), 42)

    def test_missing_name(self):
        with self.assertRaises(ParseError):
            Parser("!").parse_name()


if __name__ == "__main__":
    unittest.main()
