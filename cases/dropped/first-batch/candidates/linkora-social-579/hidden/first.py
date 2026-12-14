import unittest

from checkit.core import check_reverse_roundtrip


class Hidden(unittest.TestCase):
    def test_asked(self):
        self.assertEqual(check_reverse_roundtrip(12), 12)

    def test_rule(self):
        with self.assertRaises(TypeError):
            check_reverse_roundtrip()
