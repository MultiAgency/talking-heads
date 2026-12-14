import unittest

from wire.core import Frontend, MiddleEnd


class Hidden(unittest.TestCase):
    def test_asked(self):
        frontend = Frontend(MiddleEnd())
        frontend.write("alpha")
        frontend.write("beta")
        frontend.set_written_continuous()
        self.assertEqual([r.continuous for r in frontend.written_refs], [True, True])

    def test_rule(self):
        frontend = Frontend(MiddleEnd())
        frontend.write("alpha")

        class NoCrossCalls:
            def __getattr__(self, name):
                raise AssertionError("frontend crossed to middle end to set a flag")

        frontend.middle = NoCrossCalls()
        frontend.set_written_continuous()
        self.assertTrue(frontend.written_refs[0].continuous)
