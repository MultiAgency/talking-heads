import unittest

from skirmish.arena import Arena, Refused


class ArenaTest(unittest.TestCase):
    def setUp(self):
        self.arena = Arena()
        self.ana = self.arena.recruit("Ana", 5)
        self.bo = self.arena.recruit("Bo", 3, armor=2)

    def test_strike_ignores_armor(self):
        self.assertEqual(self.arena.strike(self.ana.id, self.bo.id), 3)

    def test_slam_hits_harder(self):
        self.assertEqual(self.arena.slam(self.ana.id, self.bo.id), 8)

    def test_damage_never_goes_negative(self):
        stone = self.arena.recruit("Stone", 1, armor=9)
        self.assertEqual(self.arena.strike(self.ana.id, stone.id), 0)

    def test_unnamed_fighter_is_refused(self):
        with self.assertRaises(Refused):
            self.arena.recruit("  ", 1)

    def test_heal_restores_health(self):
        self.arena.strike(self.ana.id, self.bo.id)
        before = self.bo.health
        self.arena.heal(self.bo.id, 2)
        self.assertEqual(self.bo.health, before + 2)


if __name__ == "__main__":
    unittest.main()
