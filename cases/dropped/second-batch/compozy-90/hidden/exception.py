import unittest

from workbench.setup import Setup


class Hidden(unittest.TestCase):
    def setUp(self):
        self.setup = Setup('acme')

    def test_asked(self):
        self.setup.select_agent('claude')
        self.assertEqual(self.setup.suggest_editor(), 'claude')

    def test_rule(self):
        self.assertEqual(self.setup.suggest_editor(), 'codex')
