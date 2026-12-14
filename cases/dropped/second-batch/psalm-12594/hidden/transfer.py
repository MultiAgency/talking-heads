import unittest

from exprkit.checker import CheckError, Checker
from exprkit.models import Var


class Hidden(unittest.TestCase):
    def setUp(self):
        self.checker = Checker()
        self.cond = Var("cond")
        self.checker.set_type(self.cond, "int")
        self.a = Var("a")
        self.checker.set_type(self.a, "int")
        self.b = Var("b")
        self.checker.set_type(self.b, "int")

    def test_asked(self):
        self.assertEqual(self.checker.check_choose(self.cond, self.a, self.b), "int")

    def test_rule(self):
        text = Var("text")
        self.checker.set_type(text, "text")
        with self.assertRaises(CheckError) as caught:
            self.checker.check_choose(text, self.a, self.b)
        message = str(caught.exception)
        self.assertIn("condition of ?:", message)
        self.assertNotIn("$<", message)
