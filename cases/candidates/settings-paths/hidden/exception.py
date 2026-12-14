import unittest

from survey.settings import Settings


class Hidden(unittest.TestCase):
    def test_asked(self):
        env = {"SURVEY_CATALOG": "/data/fields.fits", "SURVEY_OUTPUT": "/data/out", "SURVEY_WORKERS": "8"}
        self.assertEqual(Settings(env).workers, 8)

    def test_rule(self):
        env = {"SURVEY_CATALOG": "/data/fields.fits", "SURVEY_OUTPUT": "/data/out"}
        self.assertEqual(Settings(env).workers, 4)
