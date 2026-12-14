import unittest

from bot.commands import Bot


class Hidden(unittest.TestCase):
    def test_asked(self):
        self.assertEqual(Bot().handle("/version"), "live: 1.0")

    def test_rule(self):
        self.assertEqual(Bot().handle("@helper version"), "live: 1.0")
