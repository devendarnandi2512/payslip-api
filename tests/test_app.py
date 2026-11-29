import sys
import unittest

sys.path.insert(0, "src")

from app import accrue  # noqa: E402


class TestAccrue(unittest.TestCase):
    def test_accrue(self):
        self.assertEqual(accrue(2), 2)


if __name__ == "__main__":
    unittest.main()
