import unittest

from wire.core import Frontend, MiddleEnd, Refused


class FrontendTest(unittest.TestCase):
    def setUp(self):
        self.middle = MiddleEnd()
        self.frontend = Frontend(self.middle)

    def test_write_registers_ref(self):
        ref = self.frontend.write("  alpha  ")
        self.assertEqual(ref.target, "alpha")
        self.assertEqual(self.frontend.written_refs, [ref])
        self.assertEqual(self.middle.refs, [ref])

    def test_blank_target_is_refused(self):
        with self.assertRaises(Refused):
            self.frontend.write("   ")

    def test_remove(self):
        ref = self.frontend.write("alpha")
        self.frontend.remove(ref.id)
        self.assertEqual(self.frontend.written_refs, [])


if __name__ == "__main__":
    unittest.main()
