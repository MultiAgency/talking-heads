import unittest

from feedwatch.watcher import Watcher


class Hidden(unittest.TestCase):
    def test_asked(self):
        watcher = Watcher()
        entry = watcher.append_batch(['fresh']).entries[0]
        watcher.catch_up_to(-1)
        self.assertEqual([e.id for e in watcher.live_entries()], [entry.id])

    def test_rule(self):
        watcher = Watcher()
        old = watcher.append_batch(['old']).entries[0]
        watcher.append_batch(['new'])
        watcher.catch_up_to(0)
        watcher.scan(0)
        self.assertNotIn(old.id, [e.id for e in watcher.live_entries()])
