import unittest

from reviewdesk.board import Board


class Hidden(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.pr = self.board.open_pull_request('Add empty state', 'WEB-42')

    def test_asked(self):
        message = self.board.suggest_commit_message(self.pr.id, ['app.py', 'tests/test_app.py'])
        self.assertIn('app.py', message)
        self.assertIn('tests/test_app.py', message)
        commit = self.board.add_commit_for_files(self.pr.id, 'a1', ['app.py'])
        self.assertIn('app.py', commit.message)

    def test_rule(self):
        message = self.board.suggest_commit_message(self.pr.id, ['app.py'])
        self.assertTrue(message.startswith('[WEB-42]: '), message)
        commit = self.board.add_commit_for_files(self.pr.id, 'a1', ['app.py'])
        self.assertTrue(commit.message.startswith('[WEB-42]: '), commit.message)
