import unittest

from exprkit.checker import CheckError, Checker
from exprkit.models import Binary, Literal, Var


class CheckerTest(unittest.TestCase):
    def setUp(self):
        self.checker = Checker()

    def test_literal_is_int(self):
        self.assertEqual(self.checker.type_of(Literal(2)), "int")

    def test_var_type(self):
        x = Var("x")
        self.checker.set_type(x, "int")
        self.assertEqual(self.checker.type_of(x), "int")

    def test_unknown_var(self):
        with self.assertRaises(CheckError):
            self.checker.type_of(Binary("+", Var("nope"), Literal(1)))

    def test_describe_binary(self):
        self.assertEqual(self.checker.describe(Binary("+", Var("x"), Literal(1))), "(x + 1)")


if __name__ == "__main__":
    unittest.main()
