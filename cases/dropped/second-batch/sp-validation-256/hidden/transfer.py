import unittest

from scribble.config import ConfigError, Settings


class Hidden(unittest.TestCase):
    def test_asked(self):
        settings = Settings.load(env={'BRIEF_OUTPUT': '/tmp/out'})
        self.assertEqual(settings.output_dir(), '/tmp/out')

    def test_rule(self):
        settings = Settings.load(env={})
        with self.assertRaises(ConfigError):
            settings.output_dir()
