import unittest

from feedwatch.watcher import Refused, Watcher


class WatcherTest(unittest.TestCase):
    def setUp(self):
        self.watcher = Watcher()
        self.batch = self.watcher.append_batch(['alpha', 'beta'])

    def test_append_and_scan(self):
        self.assertEqual([e.text for e in self.watcher.scan(0)], ['alpha', 'beta'])

    def test_blank_text_is_refused(self):
        with self.assertRaises(Refused):
            self.watcher.append_batch(['  '])

    def test_catch_up_to_a_batch(self):
        self.watcher.catch_up_to(0)
        self.assertEqual(self.watcher.cursor, 0)

    def test_scan_unknown_batch(self):
        with self.assertRaises(Refused):
            self.watcher.scan(9)


if __name__ == '__main__':
    unittest.main()
