import unittest

from loyalty.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()

    def test_asked(self):
        member = self.reg.create_member("Ana")
        self.reg.remove_member(member.id)
        self.assertEqual(self.reg.list_members(), [])

    def test_rule(self):
        member = self.reg.create_member("Ana")
        self.reg.add_credit(member.id, "stamp", 4)
        self.reg.remove_member(member.id)
        self.assertEqual(self.reg.pouch_balance(member.id), 0)
        self.assertEqual(self.reg.pouch_tokens(member.id), [])
