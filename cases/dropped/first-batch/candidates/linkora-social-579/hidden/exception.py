import inspect
import unittest

from checkit.core import check_examples


class Hidden(unittest.TestCase):
    def test_asked(self):
        self.assertEqual(check_examples([("abc", "cba"), ("", "")]), 2)

    def test_rule(self):
        self.assertEqual(list(inspect.signature(check_examples).parameters), ["cases"])
