import unittest

from scribble.build import render
from scribble.config import Settings


class BuildTest(unittest.TestCase):
    def test_render_uses_title_and_theme(self):
        settings = Settings.load(env={'BRIEF_TITLE': 'Memo'})
        self.assertEqual(render(settings, 'Hello'), 'Memo / ==== / Hello / [theme: plain]')


if __name__ == '__main__':
    unittest.main()
