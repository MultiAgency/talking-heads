import unittest

from labbook.notebook import Notebook, Refused


class NotebookTest(unittest.TestCase):
    def setUp(self):
        self.nb = Notebook()
        self.nb.add_cell('setup', 'api', 'api=old')
        self.nb.add_cell('chart', 'gpu', 'gpu=old')

    def test_run_all_saves_each_output(self):
        self.nb.run_all({'api', 'gpu'})
        self.assertEqual(self.nb.output('setup'), 'api=ok')
        self.assertEqual(self.nb.output('chart'), 'gpu=ok')

    def test_missing_service_is_saved_as_error(self):
        self.nb.run_all({'api'})
        self.assertEqual(self.nb.output('chart'), 'error: missing service: gpu')

    def test_duplicate_cell_is_refused(self):
        with self.assertRaises(Refused):
            self.nb.add_cell('setup', 'api')


if __name__ == '__main__':
    unittest.main()
