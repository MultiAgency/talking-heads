import unittest

from scribble.config import Settings


class SettingsTest(unittest.TestCase):
    def test_defaults(self):
        settings = Settings.load(env={})
        self.assertEqual(settings.title, 'Untitled brief')
        self.assertEqual(settings.theme, 'plain')
        self.assertTrue(settings.assets_dir().endswith('assets'))

    def test_environment_overrides(self):
        settings = Settings.load(env={'BRIEF_TITLE': 'Q3', 'BRIEF_THEME': 'bold'})
        self.assertEqual(settings.title, 'Q3')
        self.assertEqual(settings.theme, 'bold')


if __name__ == '__main__':
    unittest.main()
