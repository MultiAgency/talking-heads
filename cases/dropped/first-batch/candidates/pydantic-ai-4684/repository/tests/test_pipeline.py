import unittest

from pipeline.models import Refused
from pipeline.queue import Queue


class QueueTest(unittest.TestCase):
    def test_text_result_to_dict(self):
        result = Queue().add_text('hello')
        data = result.to_dict()
        self.assertEqual(data['kind'], 'text')
        self.assertEqual(data['payload']['text'], 'hello')

    def test_blob_result_keeps_filename(self):
        result = Queue().add_blob(b'abc', 'a.bin')
        self.assertEqual(result.content.filename, 'a.bin')

    def test_get_unknown_result_is_refused(self):
        with self.assertRaises(Refused):
            Queue().get(99)


if __name__ == '__main__':
    unittest.main()
