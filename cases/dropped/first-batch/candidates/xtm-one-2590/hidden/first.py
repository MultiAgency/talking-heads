import unittest

from beacon.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()
        self.monitor = self.registry.add_monitor('Alpha watch', 'alpha', min_score=5)

    def test_asked(self):
        self.registry.resync('alpha', [(101, 7)])
        self.assertEqual([s.monitor_id for s in self.registry.list_signals(record_id=101)], [self.monitor.id])

    def test_rule(self):
        self.registry.add_monitor('Low', 'alpha', min_score=9)
        off = self.registry.add_monitor('Off', 'alpha', min_score=0)
        self.registry.set_monitor_enabled(off.id, False)
        self.registry.add_monitor('Other', 'beta', min_score=0)
        self.registry.resync('alpha', [(202, 3)])
        self.assertEqual(self.registry.list_signals(record_id=202), [])
