import math
import sys
import unittest


sys.path.insert(0, "src")

from calculator import add, divide, multiply, subtract  # noqa: E402


class TestOperations(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_subtract(self):
        self.assertEqual(subtract(2, 5), -3)

    def test_multiply(self):
        self.assertEqual(multiply(4, -2.5), -10.0)

    def test_divide(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_negative_and_float(self):
        self.assertAlmostEqual(add(-0.5, 0.25), -0.25)


class TestErrors(unittest.TestCase):
    def test_divide_by_zero(self):
        with self.assertRaisesRegex(ValueError, "zero"):
            divide(1, 0)
        with self.assertRaisesRegex(ValueError, "zero"):
            divide(1, 0.0)

    def test_invalid_input(self):
        funcs = (add, subtract, multiply, divide)
        for bad in ("1", None, True, math.nan, [1]):
            for func in funcs:
                with self.subTest(func=func.__name__, bad=bad):
                    with self.assertRaises(ValueError):
                        func(bad, 1)
                    with self.assertRaises(ValueError):
                        func(1, bad)

    def test_huge_int(self):
        big = 10 ** 400
        self.assertEqual(add(big, 1), big + 1)
        self.assertEqual(divide(big, big), 1.0)
        with self.assertRaises(ValueError):
            divide(big, 1)


if __name__ == "__main__":
    unittest.main()
