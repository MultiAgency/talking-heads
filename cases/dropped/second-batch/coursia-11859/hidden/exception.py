import unittest

from labbook.notebook import Notebook


class Hidden(unittest.TestCase):
    def setUp(self):
        self.nb = Notebook()
        self.nb.add_cell('api_cell', 'api', 'api=saved')
        self.nb.add_cell('gpu_cell', 'gpu', 'gpu=saved')

    def test_asked(self):
        result = self.nb.dry_run({'api', 'gpu'})
        self.assertEqual(result['api_cell'], 'api=ok')
        self.assertEqual(self.nb.output('api_cell'), 'api=saved')

    def test_rule(self):
        result = self.nb.dry_run({'api'})
        self.assertEqual(result['gpu_cell'], 'error: missing service: gpu')
        self.assertEqual(self.nb.output('gpu_cell'), 'gpu=saved')
