"""Generate a fake payslip with fixed figures for a given employee name."""

import math

PERIOD = "2026-11"
GROSS = 5000.00
TAX = 1000.00
PENSION = 250.00


def build_payslip(name, gross=GROSS):
    """Return the fake payslip text for `name`.

    Raises ValueError if the name is blank or `gross` is negative, NaN or not a number.
    """
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")
    if isinstance(gross, bool) or not isinstance(gross, (int, float)):
        raise ValueError(f"gross pay must be a number, got {gross!r}")
    if math.isnan(gross):
        raise ValueError("gross pay must be a number, got NaN")
    if gross < 0:
        raise ValueError(f"gross pay must not be negative, got {gross:,.2f}")
    name = name.strip()
    net = gross - TAX - PENSION
    return "\n".join(
        [
            "PAYSLIP",
            f"Employee: {name}",
            f"Period:   {PERIOD}",
            f"Gross:    {gross:,.2f}",
            f"Tax:      -{TAX:,.2f}",
            f"Pension:  -{PENSION:,.2f}",
            f"Net:      {net:,.2f}",
        ]
    )


def main():
    name = input("Enter your name: ")
    print(build_payslip(name))


if __name__ == "__main__":
    main()
