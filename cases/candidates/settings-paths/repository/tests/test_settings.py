import unittest

from survey.settings import Refused, Settings


class SettingsTest(unittest.TestCase):
    def test_log_level_defaults_to_info(self):
        self.assertEqual(Settings({}).log_level, "info")

    def test_unknown_log_level_is_refused(self):
        with self.assertRaises(Refused):
            Settings({"SURVEY_LOG_LEVEL": "loud"})
