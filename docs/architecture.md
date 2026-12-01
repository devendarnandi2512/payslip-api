# Architecture: payslip-api

Keep this short and true. Update it in the same change that alters structure, interfaces or data flow.

## Overview
<!-- What the service does and who uses it, in a few sentences. -->

## Components
| Component | Where | Responsibility |
|---|---|---|
| Application code | `src/` | `payslip.py` builds a fake payslip; `calculator.py` provides `add`, `subtract`, `multiply`, `divide`; `blackjack.py` is the blackjack game logic; `blackjack_ui.py` is its terminal interface |
| Tests | `tests/` | Unit tests, run with `python -m unittest discover -s tests` |

## Data and interfaces
- `calculator.add/subtract/multiply/divide(a, b)`: take two real numbers, return the result, raise `ValueError` for invalid input or division by zero.
- `blackjack.Game(deck=None, rng=None)`: one round. `hit()`, `stand()`, `act("hit"|"stand")`, `outcome`, `over`. Raises `ValueError` for actions after the round ends, unknown actions or an empty deck. No I/O.
- `blackjack_ui.main()`: interactive terminal game (reads stdin, writes stdout). Run with `python src/blackjack_ui.py`.

## Key decisions
See `docs/adr/`.
