import unittest

from reviewdesk.board import Board, GuidelineError


class Hidden(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.a = self.board.open_pull_request('Add empty state', 'WEB-42')
        self.b = self.board.open_pull_request('Split work', 'WEB-43')

    def test_asked(self):
        self.board.add_commit(self.a.id, 'a1', '[WEB-42]: add empty state')
        self.board.copy_commit(self.a.id, 'a1', self.b.id)
        self.assertEqual([c.sha for c in self.board.list_commits(self.b.id)], ['a1'])

    def test_rule(self):
        self.board.add_commit(self.a.id, 'bad', 'style: tidy imports')
        with self.assertRaises(GuidelineError):
            self.board.copy_commit(self.a.id, 'bad', self.b.id)
        self.assertEqual(self.board.list_commits(self.b.id), [])
