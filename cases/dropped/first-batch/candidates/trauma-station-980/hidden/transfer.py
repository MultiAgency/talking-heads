import unittest

from skirmish.arena import Arena


class Hidden(unittest.TestCase):
    def setUp(self):
        self.arena = Arena()
        self.ana = self.arena.recruit("Ana", 5)
        self.bo = self.arena.recruit("Bo", 3, armor=2)
        self.cy = self.arena.recruit("Cy", 1, armor=0)

    def test_asked(self):
        hits = self.arena.sweep(self.ana.id)
        self.assertEqual(hits[self.bo.id], 3)
        self.assertEqual(hits[self.cy.id], 5)

    def test_rule(self):
        self.arena.rally(self.ana.id, 2)
        hits = self.arena.sweep(self.ana.id)
        self.assertEqual(hits[self.bo.id], 5)
        self.assertEqual(hits[self.cy.id], 7)
