import unittest

from jobs.board import Board, Job


class Hidden(unittest.TestCase):
    def test_asked(self):
        board = Board()
        board.add(Job("a", 0, finished=10))
        board.add(Job("b", 0, finished=40))
        self.assertEqual(board.slowest(), "b")

    def test_rule(self):
        board = Board()
        board.add(Job("a", 0, finished=10))
        board.add(Job("b", 0, finished=40))
        board.add(Job("c", 0, updated=90))
        self.assertEqual(board.slowest(), "c")
