import unittest

from flowrun.engine import Engine, Refused


class EngineTest(unittest.TestCase):
    def test_start_and_finish_run(self):
        engine = Engine()
        run = engine.start_run("s-1")
        self.assertEqual(run.session_id, "s-1")
        engine.finish_run(run.id)
        self.assertEqual(run.status, "finished")

    def test_unknown_run_is_refused(self):
        with self.assertRaises(Refused):
            Engine().finish_run(99)


if __name__ == "__main__":
    unittest.main()
