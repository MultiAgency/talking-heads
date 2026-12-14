import unittest

from survey.settings import Refused, Settings


class Hidden(unittest.TestCase):
    def test_asked(self):
        env = {"SURVEY_CATALOG": "/data/fields.fits", "SURVEY_OUTPUT": "/data/out", "SURVEY_WORKERS": "2"}
        self.assertEqual(Settings(env).output_dir, "/data/out")

    def test_rule(self):
        with self.assertRaises(Refused):
            Settings({"SURVEY_CATALOG": "/data/fields.fits", "SURVEY_WORKERS": "2"})
