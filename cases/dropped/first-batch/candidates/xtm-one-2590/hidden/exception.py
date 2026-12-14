import unittest

from beacon.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()
        self.monitor = self.registry.add_monitor('Alpha', 'alpha', min_score=5)

    def test_asked(self):
        report = self.registry.resync_preview('alpha', [(401, 7)])
        entry = next(r for r in report if r['monitor_id'] == self.monitor.id)
        self.assertTrue(entry['matched'])
        self.assertEqual(entry['reason'], 'matched')

    def test_rule(self):
        low = self.registry.add_monitor('Low', 'alpha', min_score=9)
        off = self.registry.add_monitor('Off', 'alpha', min_score=0)
        self.registry.set_monitor_enabled(off.id, False)
        report = self.registry.resync_preview('alpha', [(402, 3)])
        entries = {r['monitor_id']: r for r in report}
        self.assertIn(low.id, entries)
        self.assertFalse(entries[low.id]['matched'])
        self.assertEqual(entries[low.id]['reason'], 'score below threshold')
        self.assertIn(off.id, entries)
        self.assertFalse(entries[off.id]['matched'])
        self.assertEqual(entries[off.id]['reason'], 'disabled')
