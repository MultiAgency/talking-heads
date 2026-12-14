import unittest

from feedwatch.watcher import Watcher


class Hidden(unittest.TestCase):
    def test_asked(self):
        watcher = Watcher()
        watcher.catch_up_to(-1)
        seen = []
        watcher.subscribe(seen.append)
        watcher.append_batch(['fresh'])
        self.assertEqual([e.text for e in seen], ['fresh'])

    def test_rule(self):
        watcher = Watcher()
        watcher.append_batch(['old'])
        watcher.append_batch(['new'])
        seen = []
        watcher.subscribe(seen.append)
        watcher.catch_up_to(0)
        watcher.scan(0)
        self.assertEqual(seen, [])
