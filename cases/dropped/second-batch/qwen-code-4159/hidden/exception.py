import os
import unittest
from unittest.mock import patch

from flowrun.cli import SANDBOX_MARKER, main
from flowrun.engine import Engine, Refused


class Hidden(unittest.TestCase):
    def test_asked(self):
        engine = Engine()
        with patch.dict(os.environ, {SANDBOX_MARKER: "1"}, clear=True):
            run = main(["run", "--session-id", "alpha"], engine=engine)
            self.assertEqual(run.session_id, "alpha")
            with self.assertRaises(Refused):
                main(["run", "--session-id", "alpha"], engine=engine)

    def test_rule(self):
        engine = Engine()
        with patch.dict(os.environ, {}, clear=True):
            run = main(["run", "--session-id", "beta"], engine=engine)
        self.assertEqual(run.session_id, "beta")
