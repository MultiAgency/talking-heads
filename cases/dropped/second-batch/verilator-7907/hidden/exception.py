import unittest

from wire.core import Frontend, MiddleEnd


class Hidden(unittest.TestCase):
    def test_asked(self):
        frontend = Frontend(MiddleEnd())
        frontend.write("alpha")
        frontend.write("beta")
        layout = frontend.refresh_written_layout()
        self.assertIsInstance(layout, str)
        self.assertTrue(layout)
        self.assertEqual([r.layout for r in frontend.written_refs], [layout, layout])

    def test_rule(self):
        middle = MiddleEnd()
        frontend = Frontend(middle)
        frontend.write("alpha")
        frontend.write("beta")
        frontend.refresh_written_layout()
        self.assertEqual(middle.revision, 1)
