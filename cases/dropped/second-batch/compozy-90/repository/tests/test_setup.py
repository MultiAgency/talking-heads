import unittest

from workbench.setup import Refused, Setup


class SetupTest(unittest.TestCase):
    def test_select_agents(self):
        setup = Setup('acme')
        setup.select_agent('claude').select_agent('cursor')
        self.assertEqual(setup.agents, ['claude', 'cursor'])
        self.assertEqual(setup.summary(), 'acme: claude, cursor')

    def test_unknown_agent_is_refused(self):
        with self.assertRaises(Refused):
            Setup('acme').select_agent('vim')

    def test_no_agents_summary(self):
        self.assertEqual(Setup('acme').summary(), 'acme: no agents')


if __name__ == '__main__':
    unittest.main()
