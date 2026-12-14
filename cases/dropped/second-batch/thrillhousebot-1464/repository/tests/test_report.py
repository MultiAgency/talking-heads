import unittest

from digest.report import Digest


class DigestTest(unittest.TestCase):
    def setUp(self):
        self.digest = Digest()

    def test_new_tasks_are_open(self):
        task = self.digest.add_task("Write copy")
        self.assertFalse(task.done)
        self.assertEqual(task.title, "Write copy")

    def test_blank_title_is_refused(self):
        with self.assertRaises(ValueError):
            self.digest.add_task("   ")

    def test_counts(self):
        self.digest.add_task("Write copy")
        done = self.digest.add_task("Ship it")
        self.digest.complete_task(done.id)
        self.assertIn("_2 tasks, 1 done_", self.digest.render())

    def test_completing_an_unknown_task(self):
        with self.assertRaises(KeyError):
            self.digest.complete_task(99)


if __name__ == "__main__":
    unittest.main()
