import unittest

from alerts.queue import Queue


class Hidden(unittest.TestCase):
    def test_asked(self):
        queue = Queue(limit=2)
        for ticket in (1, 2, 3):
            queue.push({"kind": "score", "ticket": ticket})
        self.assertEqual([e["ticket"] for e in queue.events], [2, 3])

    def test_rule(self):
        queue = Queue(limit=2)
        queue.push({"kind": "breach", "ticket": 1})
        queue.push({"kind": "score", "ticket": 2})
        queue.push({"kind": "score", "ticket": 3})
        self.assertIn("breach", queue.kinds())
        self.assertEqual(len(queue.events), 2)
