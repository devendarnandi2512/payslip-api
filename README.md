# payslip-api

Owned by team **payroll**. Created from the agentic SDLC golden path.

## How work gets done here

- Open an issue and add the label `agent` to have a sandboxed agent attempt it. It opens a pull request.
- **A human must review and merge every PR, including agent PRs.** `main` is protected by a repository ruleset.
- Use Claude Code in the platform workspace for interactive work; everything goes through the company gateway.
- Project facts for the agents live in [CLAUDE.md](CLAUDE.md). Edit them; that is how you teach the agents your project.

## Develop

```
python -m unittest discover -s tests
```

CI runs the same command on every pull request (`.github/workflows/ci.yml`).

## Running the tests

```
python -m unittest discover -s tests
```

This discovers and runs every unit test under `tests/`, failing if any test fails.

## Health endpoint

payslip-api does not yet expose an HTTP health endpoint: it is a library/CLI with no web server. If a service wrapper is added, it should provide a `GET /health` endpoint returning HTTP 200 when the service is up.

## Calculator

`src/calculator.py` provides `add`, `subtract`, `multiply` and `divide`. Each takes two numbers and returns the result. Invalid input (non-numbers, bool, None, NaN) and division by zero raise `ValueError`.

```python
from calculator import divide
divide(7, 2)  # 3.5
```
