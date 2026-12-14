import unittest

from feedwatch.watcher import Watcher


class Hidden(unittest.TestCase):
    def test_asked(self):
        watcher = Watcher()
        batch = watcher.append_batch(['note'])
        watcher.catch_up_to(0)
        seen = []
        watcher.subscribe(seen.append)
        replayed = watcher.replay(0)
        self.assertEqual([e.text for e in replayed], ['note'])

    def test_rule(self):
        watcher = Watcher()
        watcher.append_batch(['dropped'])
        seen = []
        watcher.subscribe(seen.append)
        watcher.replay(0)
        self.assertEqual([e.text for e in seen], ['dropped'])
