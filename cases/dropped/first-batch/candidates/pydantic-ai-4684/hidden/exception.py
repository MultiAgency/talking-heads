import unittest

from pipeline.queue import Queue


class Hidden(unittest.TestCase):
    def test_asked(self):
        queue = Queue()
        result = queue.add_text('hello')
        queue.mark_urgent(result.id)
        self.assertTrue(result.urgent)

    def test_rule(self):
        queue = Queue()
        result = queue.add_blob(b'abc', 'a.bin')
        queue.mark_urgent(result.id)
        self.assertTrue(result.urgent)
        self.assertEqual(result.content.filename, 'a.bin')
