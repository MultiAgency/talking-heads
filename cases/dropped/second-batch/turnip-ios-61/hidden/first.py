import unittest

from pinboard.audit import uncovered
from pinboard.registry import PINS, UPDATERS


class Hidden(unittest.TestCase):
    def _missing(self):
        return next(tool for tool in PINS if tool not in UPDATERS)

    def test_asked(self):
        tool = self._missing()
        table = f"| tool | version | updater |\n| --- | --- | --- |\n| {tool} | {PINS[tool]} |  |\n"
        self.assertIn(tool, uncovered(table))

    def test_rule(self):
        tool = self._missing()
        prose = f"For local use, install {tool} {PINS[tool]} from source.\n"
        self.assertIn(tool, uncovered(prose))
