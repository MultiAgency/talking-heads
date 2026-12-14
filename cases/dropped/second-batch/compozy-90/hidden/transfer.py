import json
import os
import tempfile
import unittest

from workbench.setup import Setup


class Hidden(unittest.TestCase):
    def setUp(self):
        self.setup = Setup('acme')

    def test_asked(self):
        self.setup.select_agent('claude')
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, 'defaults.json')
            self.setup.write_config(path)
            with open(path, encoding='utf-8') as handle:
                data = json.load(handle)
        self.assertEqual(data['python'], '3.12')
        self.assertIsInstance(data['ide'], str)
        self.assertTrue(data['ide'])

    def test_rule(self):
        self.setup.select_agent('cursor')
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, 'defaults.json')
            self.setup.write_config(path)
            with open(path, encoding='utf-8') as handle:
                data = json.load(handle)
        self.assertEqual(data['ide'], 'cursor')
