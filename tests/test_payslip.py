import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

sys.path.insert(0, "src")

import payslip  # noqa: E402
from payslip import build_payslip  # noqa: E402


class TestBuildPayslip(unittest.TestCase):
    def test_contains_name(self):
        self.assertIn("Employee: Jane Doe", build_payslip("Jane Doe"))

    def test_name_is_stripped(self):
        self.assertIn("Employee: Jane Doe\n", build_payslip("  Jane Doe  "))

    def test_contains_fixed_amounts(self):
        text = build_payslip("Jane")
        self.assertIn("Gross:    5,000.00", text)
        self.assertIn("Tax:      -1,000.00", text)
        self.assertIn("Pension:  -250.00", text)
        self.assertIn("Net:      3,750.00", text)

    def test_net_is_gross_minus_deductions(self):
        self.assertEqual(payslip.GROSS - payslip.TAX - payslip.PENSION, 3750.00)

    def test_blank_name_raises(self):
        for bad in ("", "   ", None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    build_payslip(bad)


class TestGross(unittest.TestCase):
    def test_negative_gross_raises_clear_error(self):
        with self.assertRaises(ValueError) as ctx:
            build_payslip("Jane", gross=-100)
        self.assertIn("gross pay must not be negative", str(ctx.exception))
        self.assertIn("-100.00", str(ctx.exception))

    def test_tiny_negative_gross_raises(self):
        with self.assertRaises(ValueError):
            build_payslip("Jane", gross=-0.01)

    def test_zero_gross_accepted(self):
        self.assertIn("Gross:    0.00", build_payslip("Jane", gross=0))

    def test_custom_gross_changes_net(self):
        text = build_payslip("Jane", gross=6000)
        self.assertIn("Gross:    6,000.00", text)
        self.assertIn("Net:      4,750.00", text)

    def test_non_numeric_gross_rejected(self):
        for bad in ("100", None, True, float("nan")):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    build_payslip("Jane", gross=bad)

    def test_default_output_unchanged(self):
        self.assertEqual(build_payslip("Jane"), build_payslip("Jane", gross=5000.00))


class TestMain(unittest.TestCase):
    def test_main_prompts_and_prints(self):
        out = io.StringIO()
        with patch("builtins.input", return_value="Jane Doe"), redirect_stdout(out):
            payslip.main()
        self.assertIn("Employee: Jane Doe", out.getvalue())


if __name__ == "__main__":
    unittest.main()
