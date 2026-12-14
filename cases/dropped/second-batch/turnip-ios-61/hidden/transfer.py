import unittest

from pinboard.audit import coverage_line
from pinboard.registry import PINS, UPDATERS


class Hidden(unittest.TestCase):
    def test_asked(self):
        covered = [tool for tool in PINS if tool in UPDATERS]
        rows = ["| tool | version | updater |", "| --- | --- | --- |"]
        for tool in covered:
            rows.append(f"| {tool} | {PINS[tool]} | {UPDATERS[tool]} |")
        self.assertEqual(coverage_line("\n".join(rows)), "All pinned tools have named updaters.")

    def test_rule(self):
        missing = next(tool for tool in PINS if tool not in UPDATERS)
        text = f"Install {missing} {PINS[missing]} from source.\n"
        self.assertEqual(coverage_line(text), f"Missing updaters: {missing}.")
