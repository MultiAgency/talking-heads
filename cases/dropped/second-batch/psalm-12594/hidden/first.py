import unittest

from exprkit.checker import CheckError, Checker
from exprkit.models import Var


class Hidden(unittest.TestCase):
    def setUp(self):
        self.checker = Checker()
        self.x = Var("x")
        self.checker.set_type(self.x, "int")
        self.y = Var("ok")
        self.checker.set_type(self.y, "int")

    def test_asked(self):
        self.assertEqual(self.checker.check_coalesce(self.x, self.y), "int")

    def test_rule(self):
        bad = Var("bad")
        self.checker.set_type(bad, "text")
        with self.assertRaises(CheckError) as caught:
            self.checker.check_coalesce(bad, self.y)
        message = str(caught.exception)
        self.assertIn("left operand of ??", message)
        self.assertNotIn("$<", message)
