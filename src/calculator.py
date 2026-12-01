"""Basic calculator: add, subtract, multiply and divide."""

import math


def _check(*values):
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError(f"operand must be a number, got {v!r}")
        if isinstance(v, float) and math.isnan(v):
            raise ValueError("operand must be a number, got NaN")


def add(a, b):
    _check(a, b)
    return a + b


def subtract(a, b):
    _check(a, b)
    return a - b


def multiply(a, b):
    _check(a, b)
    return a * b


def divide(a, b):
    _check(a, b)
    if b == 0:
        raise ValueError("cannot divide by zero")
    try:
        return a / b
    except OverflowError:
        raise ValueError("result too large") from None
