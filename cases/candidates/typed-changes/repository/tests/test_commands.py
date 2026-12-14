import unittest

from bot.commands import Bot, Refused


class BotTest(unittest.TestCase):
    def test_status_answers_both_ways(self):
        self.assertEqual(Bot().handle("/status"), "all good")
        self.assertEqual(Bot().handle("@helper status"), "all good")

    def test_unknown_command_is_refused(self):
        with self.assertRaises(Refused):
            Bot().handle("/dance")
