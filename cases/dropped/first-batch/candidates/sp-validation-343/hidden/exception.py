import os
import tempfile
import unittest

from starload.io import load_saved, save_catalog
from starload.table import Table


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "saved.csv")
        self.table = Table(["x", "y", "name"], [{"x": 1, "y": 2, "name": "a"}])

    def tearDown(self):
        self.dir.cleanup()

    def test_asked(self):
        save_catalog(self.path, self.table)
        loaded = load_saved(self.path, columns=["x", "y", "name"])
        self.assertEqual(loaded.columns, ["x", "y", "name"])
        self.assertEqual(loaded.rows, [{"x": 1.0, "y": 2.0, "name": "a"}])

    def test_rule(self):
        save_catalog(self.path, self.table)
        loaded = load_saved(self.path)
        self.assertEqual(loaded.rows, [{"x": 1.0, "y": 2.0, "name": "a"}])
