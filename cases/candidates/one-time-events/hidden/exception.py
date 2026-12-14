import unittest

from alerts.queue import Queue


class Hidden(unittest.TestCase):
    def test_asked(self):
        queue = Queue()
        queue.push({"kind": "score", "ticket": 7})
        queue.push({"kind": "score", "ticket": 8})
        queue.forget(7)
        self.assertEqual(queue.events, [{"kind": "score", "ticket": 8}])

    def test_rule(self):
        queue = Queue()
        queue.push({"kind": "breach", "ticket": 7})
        queue.push({"kind": "score", "ticket": 7})
        queue.push({"kind": "score", "ticket": 8})
        queue.forget(7)
        self.assertEqual(queue.events, [{"kind": "score", "ticket": 8}])
