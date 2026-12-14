import unittest

from beacon.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()
        self.other = self.registry.add_monitor('Other', 'beta', min_score=0)
        self.registry.receive('alpha', 301, 6)
        self.monitor = self.registry.add_monitor('Alpha', 'alpha', min_score=5)

    def test_asked(self):
        self.registry.replay(301)
        self.assertIn(self.monitor.id, [s.monitor_id for s in self.registry.list_signals(record_id=301)])

    def test_rule(self):
        low = self.registry.add_monitor('Low', 'alpha', min_score=10)
        off = self.registry.add_monitor('Off', 'alpha', min_score=0)
        self.registry.set_monitor_enabled(off.id, False)
        self.registry.replay(301)
        ids = [s.monitor_id for s in self.registry.list_signals(record_id=301)]
        self.assertNotIn(low.id, ids)
        self.assertNotIn(off.id, ids)
        self.assertNotIn(self.other.id, ids)
