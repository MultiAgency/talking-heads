import unittest

from reviewdesk.board import Board


class BoardTest(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.pr = self.board.open_pull_request('Add empty state', 'WEB-42')

    def test_open_and_add_commit(self):
        self.board.add_commit(self.pr.id, 'a1', '[WEB-42]: add empty state')
        self.assertEqual([c.sha for c in self.board.list_commits(self.pr.id)], ['a1'])

    def test_blank_title_is_refused(self):
        with self.assertRaises(ValueError):
            self.board.open_pull_request('  ', 'WEB-42')

    def test_list_commits_is_a_copy(self):
        self.board.add_commit(self.pr.id, 'a1', '[WEB-42]: add empty state')
        self.board.list_commits(self.pr.id).clear()
        self.assertEqual(len(self.board.list_commits(self.pr.id)), 1)


if __name__ == '__main__':
    unittest.main()
