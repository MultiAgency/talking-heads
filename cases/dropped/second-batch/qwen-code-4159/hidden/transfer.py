import os
import unittest
from unittest.mock import patch

from flowrun.cli import SANDBOX_MARKER, main
from flowrun.engine import Engine, Refused


class Hidden(unittest.TestCase):
    def setUp(self):
        self.engine = Engine()
        self.run = self.engine.start_run()

    def test_asked(self):
        with patch.dict(os.environ, {SANDBOX_MARKER: "1"}, clear=True):
            run = main(["finish", str(self.run.id), "--parent-session", "p-1"], engine=self.engine)
        self.assertEqual(run.session_id, "p-1")
        self.assertEqual(run.status, "finished")

    def test_rule(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(Refused):
                main(["finish", str(self.run.id), "--parent-session", "p-1"], engine=self.engine)
        self.assertEqual(self.run.session_id, "")
