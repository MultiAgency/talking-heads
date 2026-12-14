import unittest

from jobs.board import Board, Job


class BoardTest(unittest.TestCase):
    def test_running_lists_unfinished_jobs(self):
        board = Board()
        board.add(Job("a", 0, finished=10))
        board.add(Job("b", 0, updated=5))
        self.assertEqual(board.running(), ["b"])
