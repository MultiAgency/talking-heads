import unittest

from skirmish.arena import Arena


class Hidden(unittest.TestCase):
    def setUp(self):
        self.arena = Arena()
        self.ana = self.arena.recruit("Ana", 5)
        self.bo = self.arena.recruit("Bo", 3, armor=2)

    def test_asked(self):
        self.arena.rally(self.ana.id, 2)
        self.assertEqual(self.arena.strike(self.ana.id, self.bo.id), 5)

    def test_rule(self):
        self.arena.rally(self.ana.id, 2)
        self.assertEqual(self.arena.slam(self.ana.id, self.bo.id), 10)
        self.assertEqual(self.arena.slam(self.ana.id, self.bo.id), 10)
