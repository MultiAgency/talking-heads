import unittest

from bot.commands import Bot, Refused


class Hidden(unittest.TestCase):
    def test_asked(self):
        bot = Bot()
        self.assertEqual(bot.handle("/rollback 2.3"), "rolling back 2.3")
        self.assertEqual(bot.log, [("rollback", "2.3")])

    def test_rule(self):
        bot = Bot()
        try:
            bot.handle("@helper rollback 2.3")
        except Refused:
            pass
        self.assertEqual(bot.log, [])
