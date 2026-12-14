import unittest

from beacon.registry import Refused, Registry


class RegistryTest(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()
        self.monitor = self.registry.add_monitor('Alpha', 'alpha', min_score=5)

    def test_live_intake_matches_route_enabled_and_threshold(self):
        self.registry.receive('alpha', 1, 7)
        self.registry.receive('beta', 2, 7)
        self.registry.receive('alpha', 3, 2)
        self.assertEqual([s.record_id for s in self.registry.list_signals(route='alpha')], [1])

    def test_disabled_monitor_does_not_receive_signals(self):
        self.registry.set_monitor_enabled(self.monitor.id, False)
        self.registry.receive('alpha', 4, 9)
        self.assertEqual(self.registry.list_signals(record_id=4), [])

    def test_blank_monitor_name_is_refused(self):
        with self.assertRaises(Refused):
            self.registry.add_monitor('  ', 'alpha')

    def test_list_signals_can_filter_by_record(self):
        self.registry.receive('alpha', 5, 8)
        self.registry.receive('alpha', 6, 8)
        self.assertEqual([s.record_id for s in self.registry.list_signals(record_id=6)], [6])


if __name__ == '__main__':
    unittest.main()
