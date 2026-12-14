import unittest

from exprkit.checker import Checker


class Hidden(unittest.TestCase):
    def setUp(self):
        self.checker = Checker()

    def test_asked(self):
        price = self.checker.declare("price")
        self.checker.set_type(price, "int")
        self.assertIs(self.checker.get("price"), price)

    def test_rule(self):
        price = self.checker.declare("price")
        self.assertEqual(price.id, "price")
