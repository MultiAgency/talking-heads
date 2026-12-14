import unittest

from digest.report import Digest


class Hidden(unittest.TestCase):
    def setUp(self):
        self.digest = Digest()

    def test_asked(self):
        self.digest.add_task("Write copy", tags=["docs"])
        self.digest.add_task("Fix crash", tags=["bug"])
        self.digest.add_task("Water plants")
        lines = self.digest.render().splitlines()
        self.assertTrue(any(line.startswith("###") and "docs" in line for line in lines))
        self.assertTrue(any(line.startswith("###") and "bug" in line for line in lines))
        self.assertTrue(any("Write copy" in line for line in lines))
        self.assertTrue(any("Fix crash" in line for line in lines))
        self.assertTrue(any("Water plants" in line for line in lines))

    def test_rule(self):
        self.digest.add_task("Write copy", tags=["do\u202acs`x"])
        out = self.digest.render()
        self.assertNotIn("\u202a", out)
        heading = [line for line in out.splitlines() if line.startswith("###")][0]
        self.assertEqual(heading.count("`") % 2, 0)


if __name__ == "__main__":
    unittest.main()
