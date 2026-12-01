# Plan: payslip-api

The roadmap and the approved plans. Updated when a plan is approved (`/sdlc:start` does this) and when scope changes.

## Goal
<!-- What this service is for and what "done" looks like. -->

## Roadmap
| # | Item | Issue | Status |
|---|---|---|---|
| 1 | Initial service from the golden path | | Done |
| 2 | Reject negative gross pay | #2 | In review (PR #3) |
| 3 | Build a calculator | #15 | Done (PR #16) |
| 4 | Blackjack game (terminal) | #18 | In review |

## Approved plans
### Reject negative gross pay (issue #2, 2026-11-29)
- Add optional `gross` parameter to `build_payslip(name, gross=GROSS)`.
- Negative gross raises `ValueError` with a clear message; zero and positive accepted.
- Non-numeric gross (str, None, bool, NaN) rejected.
- Default output unchanged.
- Tests for each case. Out of scope: tax/pension calculation, CLI prompt for gross.

### Build a calculator (issue #15, 2026-12-01)
- New `src/calculator.py` with `add`, `subtract`, `multiply`, `divide`.
- Non-numeric, bool, None and NaN input raise `ValueError`; division by zero raises `ValueError`.
- Tests in `tests/test_calculator.py`.
- Open questions were not answered, so defaults were used: library only (no CLI), four basic operations, standalone (unrelated to payslips).

### Build a blackjack game (issue #18, 2026-12-01)
- `src/blackjack.py`: deck, hand values (soft aces), `Game` round logic with hit/stand, dealer draws to 17 and stands on soft 17, outcomes (win, loss, push, blackjack).
- `src/blackjack_ui.py`: terminal game with ASCII card art, colour, hidden dealer card, replay loop and score.
- Answers to open questions: terminal play, dealer stands on soft 17, 3:2 blackjack (label only).
- Tests in `tests/test_blackjack.py` with fixed decks. ADR 0001 records the dealer and UI decisions.
- Out of scope: betting and chips, splitting, doubling down, insurance, multiple players, multiple decks.
