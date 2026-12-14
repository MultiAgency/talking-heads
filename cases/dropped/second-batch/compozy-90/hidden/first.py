import unittest

from workbench.setup import Refused, Setup


class Hidden(unittest.TestCase):
    def setUp(self):
        self.setup = Setup('acme')

    def test_asked(self):
        self.setup.select_agent('claude')
        defaults = self.setup.suggest_defaults()
        self.assertEqual(defaults['python'], '3.12')
        self.assertIsInstance(defaults['ide'], str)
        self.assertTrue(defaults['ide'])

    def test_rule(self):
        self.setup.select_agent('claude')
        self.assertEqual(self.setup.suggest_defaults()['ide'], 'claude')
        other = Setup('beta')
        other.select_agent('cursor')
        self.assertEqual(other.suggest_defaults()['ide'], 'cursor')
