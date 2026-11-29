# Plan

## Issue #2: Reject negative gross pay
- Add optional `gross` parameter to `build_payslip(name, gross=GROSS)`.
- Negative gross raises `ValueError` with a clear message; zero and positive accepted.
- Non-numeric gross (str, None, bool, NaN) rejected.
- Default output unchanged.
- Tests for each case. Out of scope: tax/pension calculation, CLI prompt for gross.
