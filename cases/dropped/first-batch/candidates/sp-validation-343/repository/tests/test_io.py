import os
import tempfile
import unittest

from starload.io import read_csv, read_json, save_catalog
from starload.table import Table


class IOTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "cat.csv")

    def tearDown(self):
        self.dir.cleanup()

    def test_read_csv_uses_header(self):
        with open(self.path, "w", newline="") as f:
            f.write("name,value\na,1\n")
        table = read_csv(self.path)
        self.assertEqual(table.columns, ["name", "value"])
        self.assertEqual(table.column("name"), ["a"])

    def test_read_json_list(self):
        with open(self.path, "w") as f:
            f.write('[{"name": "a", "value": 1}]')
        table = read_json(self.path)
        self.assertEqual(table.columns, ["name", "value"])
        self.assertEqual(table.column("value"), [1])

    def test_save_catalog_has_fixed_columns(self):
        table = Table(["x", "y", "name"], [{"x": 1, "y": 2, "name": "a"}])
        save_catalog(self.path, table)
        with open(self.path) as f:
            self.assertEqual(f.readline().strip(), "x,y,name")


if __name__ == "__main__":
    unittest.main()
