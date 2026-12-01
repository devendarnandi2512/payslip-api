import math
import unittest

import sys

sys.path.insert(0, "src")

import calculator as c  # noqa: E402


class TestCalculator(unittest.TestCase):
    def test_ops(self):
        self.assertEqual(c.add(2, 3), 5)
        self.assertEqual(c.subtract(2, 5), -3)
        self.assertEqual(c.multiply(-2, 4), -8)
        self.assertEqual(c.divide(7, 2), 3.5)
        self.assertAlmostEqual(c.add(0.1, 0.2), 0.3)

    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "zero"):
            c.divide(1, 0)

    def test_invalid(self):
        for bad in ("1", None, True, math.nan, [1]):
            for f in (c.add, c.subtract, c.multiply, c.divide):
                with self.assertRaises(ValueError):
                    f(bad, 1)
                with self.assertRaises(ValueError):
                    f(1, bad)

    def test_huge_int(self):
        big = 10 ** 400
        self.assertEqual(c.add(big, 1), big + 1)
        self.assertEqual(c.divide(big, big), 1.0)
        with self.assertRaises(ValueError):
            c.divide(big, 1)


if __name__ == "__main__":
    unittest.main()
