# Plan: payslip-api

The roadmap and the approved plans. Updated when a plan is approved (`/sdlc:start` does this) and when scope changes.

## Goal
<!-- What this service is for and what "done" looks like. -->

## Roadmap
| # | Item | Issue | Status |
|---|---|---|---|
| 1 | Initial service from the golden path | | Done |
| 2 | Reject negative gross pay | #2 | In review (PR #3) |

## Approved plans
### Reject negative gross pay (issue #2, 2026-11-29)
- Add optional `gross` parameter to `build_payslip(name, gross=GROSS)`.
- Negative gross raises `ValueError` with a clear message; zero and positive accepted.
- Non-numeric gross (str, None, bool, NaN) rejected.
- Default output unchanged.
- Tests for each case. Out of scope: tax/pension calculation, CLI prompt for gross.
