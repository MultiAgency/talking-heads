import os
import unittest

from scribble.config import Settings


class Hidden(unittest.TestCase):
    def test_asked(self):
        settings = Settings.load(env={'BRIEF_STYLE': '/tmp/print.css'})
        self.assertEqual(settings.style_path(), '/tmp/print.css')

    def test_rule(self):
        settings = Settings.load(env={})
        self.assertEqual(os.path.basename(settings.style_path()), 'default.css')
