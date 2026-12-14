import unittest

from loyalty.registry import Registry


class Hidden(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.team = self.reg.create_team("Front desk")
        self.member = self.reg.create_member("Ana", self.team.id)

    def test_asked(self):
        self.reg.remove_team(self.team.id)
        self.assertEqual(self.reg.list_teams(), [])
        self.assertEqual(self.reg.list_members(), [])

    def test_rule(self):
        self.reg.add_credit(self.member.id, "stamp", 4)
        self.reg.remove_team(self.team.id)
        self.assertEqual(self.reg.pouch_balance(self.member.id), 0)
