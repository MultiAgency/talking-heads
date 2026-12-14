import unittest

from pipeline.models import Result, TextContent


class Hidden(unittest.TestCase):
    def test_asked(self):
        result = Result(1, 'text', TextContent('hello'))
        loaded = Result.from_dict(result.to_dict())
        self.assertIsInstance(loaded.content, TextContent)
        self.assertEqual(loaded.content.text, 'hello')

    def test_rule(self):
        loaded = Result.from_dict({'id': 7, 'kind': 'text', 'payload': {'text': 'hi'}})
        self.assertEqual(loaded.kind, 'text')
        self.assertEqual(loaded.content.text, 'hi')
