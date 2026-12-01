# Progress: payslip-api

A log of what was done, what is next and what is blocked. Add an entry for every change that is ready for review.
Newest first.

## Status
Project created from the golden path. Issue #2 (reject negative gross pay) is in review.

## Log
### 2026-12-01: Blackjack game (issue #18)
Done: `src/blackjack.py` (game logic), `src/blackjack_ui.py` (terminal UI), tests in `tests/test_blackjack.py`, ADR 0001. Play with `python src/blackjack_ui.py`.
Next: human review and merge.
Blocked: nothing.

### 2026-12-01: Build a calculator (issue #15)
Done: `src/calculator.py` with `add`, `subtract`, `multiply`, `divide` and input validation (`ValueError` for invalid input and division by zero). Tests in `tests/test_calculator.py`.
Next: human review and merge.
Blocked: nothing. Scope defaults (library only, four operations, standalone) were assumed because the issue's open questions were unanswered.

### 2026-11-29: Reject negative gross pay (issue #2, PR #3)
Done: `build_payslip(name, gross=GROSS)` now validates `gross`: negative, NaN, bool and non-numeric values raise `ValueError`.
Tests added in `tests/test_payslip.py` (`TestGross`).
Next: human review and merge.
Blocked: nothing. Known gap (out of scope): tax and pension are fixed, so a small gross can give a negative net.
