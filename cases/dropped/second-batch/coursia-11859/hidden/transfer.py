import unittest

from labbook.notebook import Notebook


class Hidden(unittest.TestCase):
    def setUp(self):
        self.nb = Notebook()
        self.nb.add_cell('api_cell', 'api', 'api=old')
        self.nb.add_cell('gpu_cell', 'gpu', 'gpu=old')

    def test_asked(self):
        self.nb.set_source('api_cell', 'api')
        self.nb.refresh_service('api', {'api', 'gpu'})
        self.assertEqual(self.nb.output('api_cell'), 'api=ok')

    def test_rule(self):
        self.nb.refresh_service('api', {'api'})
        self.assertEqual(self.nb.output('gpu_cell'), 'gpu=old')
