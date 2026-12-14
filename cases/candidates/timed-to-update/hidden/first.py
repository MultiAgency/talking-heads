import unittest

from jobs.board import Board, Job


class Hidden(unittest.TestCase):
    def test_asked(self):
        board = Board()
        board.add(Job("a", 0, finished=10))
        board.add(Job("b", 0, finished=30))
        self.assertEqual(board.average_duration(), 20)

    def test_rule(self):
        board = Board()
        board.add(Job("a", 0, finished=10))
        board.add(Job("b", 0, updated=50))
        self.assertEqual(board.average_duration(), 30)
