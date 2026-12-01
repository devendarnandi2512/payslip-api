"""A small calculator: add, subtract, multiply and divide."""

import math


def _check(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a number, got {value!r}")
    if isinstance(value, float) and math.isnan(value):
        raise ValueError(f"{label} must be a number, got NaN")
    return value


def add(a, b):
    """Return a + b. Raises ValueError for non-numeric or NaN input."""
    return _check(a, "a") + _check(b, "b")


def subtract(a, b):
    """Return a - b. Raises ValueError for non-numeric or NaN input."""
    return _check(a, "a") - _check(b, "b")


def multiply(a, b):
    """Return a * b. Raises ValueError for non-numeric or NaN input."""
    return _check(a, "a") * _check(b, "b")


def divide(a, b):
    """Return a / b. Raises ValueError for invalid input or division by zero."""
    _check(a, "a")
    _check(b, "b")
    if b == 0:
        raise ValueError("cannot divide by zero")
    try:
        return a / b
    except OverflowError:
        raise ValueError("result too large") from None
