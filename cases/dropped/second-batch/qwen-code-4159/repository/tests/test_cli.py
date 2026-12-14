import unittest

from flowrun.cli import main
from flowrun.engine import Engine


class CliTest(unittest.TestCase):
    def test_run_and_list(self):
        engine = Engine()
        run = main(["run"], engine=engine)
        self.assertEqual(main(["list"], engine=engine), [run])

    def test_finish_run(self):
        engine = Engine()
        run = main(["run"], engine=engine)
        self.assertEqual(main(["finish", str(run.id)], engine=engine).status, "finished")


if __name__ == "__main__":
    unittest.main()
