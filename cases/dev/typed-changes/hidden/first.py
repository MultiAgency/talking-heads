import unittest

from bot.commands import Bot, Refused


class Hidden(unittest.TestCase):
    def test_asked(self):
        bot = Bot()
        self.assertEqual(bot.handle("/fix 42"), "fixing 42")
        self.assertEqual(bot.log, [("fix", "42")])

    def test_rule(self):
        bot = Bot()
        try:
            bot.handle("@helper fix 42")
        except Refused:
            pass
        self.assertEqual(bot.log, [])
