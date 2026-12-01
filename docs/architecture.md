# Architecture: payslip-api

Keep this short and true. Update it in the same change that alters structure, interfaces or data flow.

## Overview
<!-- What the service does and who uses it, in a few sentences. -->

## Components
| Component | Where | Responsibility |
|---|---|---|
| Application code | `src/` | `payslip.py` builds a fake payslip; `calculator.py` provides `add`, `subtract`, `multiply`, `divide` |
| Tests | `tests/` | Unit tests, run with `python -m unittest discover -s tests` |

## Data and interfaces
- `calculator.add/subtract/multiply/divide(a, b)`: take two real numbers, return the result, raise `ValueError` for invalid input or division by zero.

## Key decisions
See `docs/adr/`.
