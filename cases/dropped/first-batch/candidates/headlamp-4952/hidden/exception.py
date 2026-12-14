import unittest

from reviewdesk.board import Board


class Hidden(unittest.TestCase):
    def setUp(self):
        self.board = Board()
        self.pr = self.board.open_pull_request('Add empty state', 'WEB-42')

    def test_asked(self):
        self.board.record_merge(self.pr.id, 'm1', '[WEB-42]: merge #7')
        self.assertEqual(self.pr.merge_message, '[WEB-42]: merge #7')

    def test_rule(self):
        self.board.record_merge(self.pr.id, 'm1', 'Merge pull request #7 from ana/launch')
        self.assertEqual(self.pr.merge_message, 'Merge pull request #7 from ana/launch')
