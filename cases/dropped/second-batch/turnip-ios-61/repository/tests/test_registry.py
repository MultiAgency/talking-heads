import unittest

from pinboard.guide import GUIDE
from pinboard.registry import PINS, UPDATERS


class RegistryTest(unittest.TestCase):
    def test_pins_have_versions(self):
        self.assertTrue(all(PINS.values()))

    def test_guide_names_known_tools(self):
        for tool in PINS:
            self.assertIn(tool, GUIDE)

    def test_updaters_are_scripts(self):
        for script in UPDATERS.values():
            self.assertTrue(script.startswith("scripts/"))


if __name__ == "__main__":
    unittest.main()
