import unittest

from digest.report import Digest


class Hidden(unittest.TestCase):
    def test_asked(self):
        digest = Digest()
        digest.add_task("Write copy")
        self.assertIn("built by the standup digest", digest.render())

    def test_rule(self):
        digest = Digest()
        digest.add_task("Write copy")
        lines = digest.render().strip().splitlines()
        self.assertEqual(lines[-1], "_built by the standup digest_")


if __name__ == "__main__":
    unittest.main()
