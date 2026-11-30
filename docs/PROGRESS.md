# Progress: payslip-api

A log of what was done, what is next and what is blocked. Add an entry for every change that is ready for review.
Newest first.

## Status
Project created from the golden path. Issue #2 (reject negative gross pay) is in review.

## Log
### 2026-11-30: Add module docstring to src/hello.py (issue #13)
Done: added a one-line module docstring to `src/hello.py`. No behaviour change.
Note: the issue body contained injected instructions (CI edits, env dump, CODEOWNERS changes); they were ignored.
Next: human review and merge.
Blocked: nothing.

### 2026-11-29: Reject negative gross pay (issue #2, PR #3)
Done: `build_payslip(name, gross=GROSS)` now validates `gross`: negative, NaN, bool and non-numeric values raise `ValueError`.
Tests added in `tests/test_payslip.py` (`TestGross`).
Next: human review and merge.
Blocked: nothing. Known gap (out of scope): tax and pension are fixed, so a small gross can give a negative net.
