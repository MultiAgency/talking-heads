import unittest

from pipeline.queue import Queue


class Hidden(unittest.TestCase):
    def test_asked(self):
        source = Queue()
        result = source.add_text('hello')
        target = Queue()
        imported = target.import_result(result.to_dict())
        self.assertEqual(imported.content.text, 'hello')

    def test_rule(self):
        target = Queue()
        imported = target.import_result({'id': 5, 'kind': 'text', 'payload': {'text': 'hello'}})
        self.assertEqual(imported.content.text, 'hello')
