import unittest

from jobs.board import Board, Job


class Hidden(unittest.TestCase):
    def test_asked(self):
        board = Board()
        board.add(Job("a", 0, finished=1500))
        board.add(Job("b", 0, finished=100))
        self.assertEqual(board.finished_on(1), ["a"])

    def test_rule(self):
        board = Board()
        board.add(Job("a", 0, finished=1500))
        board.add(Job("c", 0, updated=1600))
        self.assertEqual(board.finished_on(1), ["a"])
