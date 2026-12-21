import unittest
import app


class Tests(unittest.TestCase):
    def test_recheck(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as path:
            self.assertEqual(app.preflight(path, 10**30), "insufficient space")
            self.assertEqual(app.preflight(path, 0), "ready")
        self.assertEqual(app.preflight(path), "missing directory")
