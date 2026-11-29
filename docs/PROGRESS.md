# Progress

## 2026-11-29: Issue #2, reject negative gross pay
- `build_payslip(name, gross=GROSS)` now validates `gross`: negative, NaN, bool and non-numeric values raise `ValueError`.
- Tests added in `tests/test_payslip.py` (`TestGross`).
- Known gap (out of scope): tax and pension are fixed, so a small gross can give a negative net.
