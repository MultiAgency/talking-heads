import unittest

from checkit.core import reverse, sort_words


class CoreTest(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(reverse("abc"), "cba")

    def test_reverse_empty(self):
        self.assertEqual(reverse(""), "")

    def test_sort_words(self):
        self.assertEqual(sort_words("beta alpha"), "alpha beta")

    def test_sort_words_empty(self):
        self.assertEqual(sort_words(""), "")


if __name__ == "__main__":
    unittest.main()
