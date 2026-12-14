import unittest

from digest.mdsafe import code_span


class CodeSpanTest(unittest.TestCase):
    def test_wraps_text(self):
        self.assertEqual(code_span("hello"), "`hello`")

    def test_backtick_cannot_close_the_span(self):
        self.assertEqual(code_span("a`b"), "`a'b`")

    def test_hidden_characters_are_dropped(self):
        self.assertEqual(code_span("a\u202eb"), "`ab`")


if __name__ == "__main__":
    unittest.main()
