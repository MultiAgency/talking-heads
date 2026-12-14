import os
import unittest
from unittest.mock import patch

from flowrun.cli import SANDBOX_MARKER, main
from flowrun.engine import Refused


class Hidden(unittest.TestCase):
    def test_asked(self):
        with patch.dict(os.environ, {SANDBOX_MARKER: "1"}, clear=True):
            run = main(["run", "--handoff-session", "s-1"])
        self.assertEqual(run.session_id, "s-1")

    def test_rule(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(Refused):
                main(["run", "--handoff-session", "s-1"])
