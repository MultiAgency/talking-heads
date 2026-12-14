import unittest

from checkit.core import check_sort_words_preserves


class Hidden(unittest.TestCase):
    def test_asked(self):
        self.assertEqual(check_sort_words_preserves(12), 12)

    def test_rule(self):
        with self.assertRaises(TypeError):
            check_sort_words_preserves()
