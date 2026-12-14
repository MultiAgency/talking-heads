import unittest

from digest.report import Digest


class Hidden(unittest.TestCase):
    def setUp(self):
        self.digest = Digest()

    def test_asked(self):
        self.digest.add_task("Write copy")
        done = self.digest.add_task("Ship it")
        self.digest.complete_task(done.id)
        lines = self.digest.render().splitlines()
        opened = [line for line in lines if "[ ]" in line]
        closed = [line for line in lines if "[x]" in line]
        self.assertEqual(len(opened), 1)
        self.assertEqual(len(closed), 1)
        self.assertIn("Write copy", opened[0])
        self.assertIn("Ship it", closed[0])

    def test_rule(self):
        self.digest.add_task("Pay \u202einvoice`now\x07")
        out = self.digest.render()
        self.assertNotIn("\u202e", out)
        self.assertNotIn("\x07", out)
        line = [item for item in out.splitlines() if "invoice" in item][0]
        self.assertEqual(line.count("`") % 2, 0)


if __name__ == "__main__":
    unittest.main()
