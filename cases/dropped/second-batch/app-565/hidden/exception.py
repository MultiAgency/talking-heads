import unittest

from loyalty.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.member = self.reg.create_member("Ana")

    def test_asked(self):
        self.reg.park_member(self.member.id)
        self.assertEqual(self.reg.list_members(), [])
        self.reg.restore_member(self.member.id)
        self.assertEqual([m.id for m in self.reg.list_members()], [self.member.id])

    def test_rule(self):
        self.reg.add_credit(self.member.id, "stamp", 4)
        self.reg.park_member(self.member.id)
        self.reg.restore_member(self.member.id)
        self.assertEqual(self.reg.pouch_balance(self.member.id), 4)
