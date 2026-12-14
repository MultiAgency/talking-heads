import unittest

from labbook.notebook import Notebook


class Hidden(unittest.TestCase):
    def setUp(self):
        self.nb = Notebook()
        self.nb.add_cell('intro', 'api', 'api=old')

    def test_asked(self):
        self.nb.set_source('intro', 'api')
        self.nb.refresh_cell('intro', {'api'})
        self.assertEqual(self.nb.output('intro'), 'api=ok')

    def test_rule(self):
        self.nb.add_cell('chart', 'gpu', 'gpu=old')
        self.nb.refresh_cell('intro', {'api'})
        self.assertEqual(self.nb.output('chart'), 'gpu=old')
