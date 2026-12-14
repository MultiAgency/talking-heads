import os
import tempfile
import unittest

from starload.io import read_ascii


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "cat.txt")

    def tearDown(self):
        self.dir.cleanup()

    def write(self, text):
        with open(self.path, "w") as f:
            f.write(text)

    def test_asked(self):
        self.write("RA DEC MAG\n10.0 20.0 5\n")
        table = read_ascii(self.path, "RA", "DEC")
        self.assertEqual(table.columns, ["x", "y"])
        self.assertEqual(table.rows, [{"x": 10.0, "y": 20.0}])

    def test_rule(self):
        self.write("alpha delta mag\n1.5 2.5 7\n")
        table = read_ascii(self.path, "alpha", "delta")
        self.assertEqual(table.rows, [{"x": 1.5, "y": 2.5}])
