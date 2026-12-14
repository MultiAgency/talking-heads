import unittest

from alerts.queue import Queue


class QueueTest(unittest.TestCase):
    def test_events_come_out_in_order(self):
        queue = Queue()
        queue.push({"kind": "score", "ticket": 1})
        queue.push({"kind": "breach", "ticket": 2})
        self.assertEqual(queue.pop(), {"kind": "score", "ticket": 1})
        self.assertEqual(queue.kinds(), ["breach"])
