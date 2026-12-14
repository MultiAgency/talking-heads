import unittest

from alerts.queue import Queue


class Hidden(unittest.TestCase):
    def test_asked(self):
        queue = Queue()
        for ticket in (1, 2, 3, 4):
            queue.push({"kind": "score", "ticket": ticket})
        queue.trim(2)
        self.assertEqual([e["ticket"] for e in queue.events], [3, 4])

    def test_rule(self):
        queue = Queue()
        queue.push({"kind": "breach", "ticket": 1})
        for ticket in (2, 3, 4):
            queue.push({"kind": "score", "ticket": ticket})
        queue.trim(2)
        self.assertIn("breach", queue.kinds())
        self.assertEqual(len(queue.events), 2)
