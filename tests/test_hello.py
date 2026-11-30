import contextlib
import io
import sys
import unittest

sys.path.insert(0, "src")

from hello import main  # noqa: E402


class TestHello(unittest.TestCase):
    def test_main_prints_greeting(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            main()
        self.assertEqual(buf.getvalue(), "Hello, world!\n")


if __name__ == "__main__":
    unittest.main()
