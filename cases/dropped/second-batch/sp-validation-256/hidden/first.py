import unittest

from scribble.config import ConfigError, Settings


class Hidden(unittest.TestCase):
    def test_asked(self):
        settings = Settings.load(env={'BRIEF_TEMPLATES': '/tmp/templates'})
        self.assertEqual(settings.templates_dir(), '/tmp/templates')

    def test_rule(self):
        settings = Settings.load(env={})
        with self.assertRaises(ConfigError):
            settings.templates_dir()
