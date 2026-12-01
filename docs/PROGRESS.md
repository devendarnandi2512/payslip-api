# Progress: payslip-api

A log of what was done, what is next and what is blocked. Add an entry for every change that is ready for review.
Newest first.

## Status
Project created from the golden path. Issue #2 (reject negative gross pay) is in review.

## Log
### 2026-12-01: Add calculator (issue #15)
Done: `src/calculator.py` with `add`, `subtract`, `multiply`, `divide`; invalid input (non-numeric, bool, None, NaN) and division by zero raise `ValueError`. Tests in `tests/test_calculator.py`.
Next: human review. Open questions on CLI/extra operations remain; library only for now.
Blocked: nothing.

### 2026-11-29: Reject negative gross pay (issue #2, PR #3)
Done: `build_payslip(name, gross=GROSS)` now validates `gross`: negative, NaN, bool and non-numeric values raise `ValueError`.
Tests added in `tests/test_payslip.py` (`TestGross`).
Next: human review and merge.
Blocked: nothing. Known gap (out of scope): tax and pension are fixed, so a small gross can give a negative net.
