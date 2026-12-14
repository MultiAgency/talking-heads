import unittest

from skirmish.arena import Arena


class Hidden(unittest.TestCase):
    def setUp(self):
        self.arena = Arena()
        self.ana = self.arena.recruit("Ana", 5)
        self.bo = self.arena.recruit("Bo", 3, armor=2)

    def test_asked(self):
        self.assertEqual(self.arena.throw_bomb(self.ana.id, self.bo.id), 6)
        self.assertEqual(self.bo.health, 14)

    def test_rule(self):
        self.arena.rally(self.ana.id, 3)
        self.assertEqual(self.arena.throw_bomb(self.ana.id, self.bo.id), 6)
        self.assertEqual(self.bo.health, 14)
