import unittest

from loyalty.registry import Refused, Registry


class RegistryTest(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.team = self.reg.create_team("Front desk")
        self.member = self.reg.create_member("Ana", self.team.id)

    def test_create_and_list_members(self):
        self.assertEqual([m.name for m in self.reg.list_members()], ["Ana"])
        self.assertEqual([m.name for m in self.reg.list_members(self.team.id)], ["Ana"])

    def test_blank_names_refused(self):
        with self.assertRaises(Refused):
            self.reg.create_team("  ")
        with self.assertRaises(Refused):
            self.reg.create_member("  ")

    def test_credits_add_to_pouch(self):
        self.reg.add_credit(self.member.id, "coffee", 3)
        self.reg.add_credit(self.member.id, "coffee", 2)
        self.assertEqual(self.reg.pouch_balance(self.member.id), 5)
        self.assertEqual(self.reg.pouch_tokens(self.member.id), ["coffee"])

    def test_unknown_team_refused(self):
        with self.assertRaises(Refused):
            self.reg.create_member("Bo", 99)


if __name__ == "__main__":
    unittest.main()
