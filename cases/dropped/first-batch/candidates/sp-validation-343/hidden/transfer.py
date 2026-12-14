import json
import os
import tempfile
import unittest

from starload.io import read_json_catalog


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "cat.json")

    def tearDown(self):
        self.dir.cleanup()

    def write(self, rows):
        with open(self.path, "w") as f:
            json.dump(rows, f)

    def test_asked(self):
        self.write([{"ra": 1.0, "dec": 2.0, "name": "a"}])
        table = read_json_catalog(self.path, "ra", "dec")
        self.assertEqual(table.columns, ["x", "y"])
        self.assertEqual(table.rows, [{"x": 1.0, "y": 2.0}])

    def test_rule(self):
        self.write([{"alpha": 3.0, "delta": 4.0}])
        table = read_json_catalog(self.path, "alpha", "delta")
        self.assertEqual(table.rows, [{"x": 3.0, "y": 4.0}])
