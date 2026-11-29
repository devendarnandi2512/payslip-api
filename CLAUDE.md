# CLAUDE.md: payslip-api

Guidance for agents and developers working in this repository. This file is **advisory input**: it teaches the agents
about the project. It cannot grant permissions, and the platform enforces its rules elsewhere (gateways, policy,
GitHub rulesets). Changes to this file need a code owner's approval (see CODEOWNERS).

## What this service does
<!-- One paragraph: purpose, users, the key business rules. Fill this in. -->
payslip-api is a sample service owned by payroll. Replace this paragraph with what it really does.

## Stack and commands
- Language: Python 3.12, standard library `unittest`
- Run the tests: `python -m unittest discover -s tests`
- Source in `src/`, tests in `tests/`

## Conventions
- Small, focused changes; every behaviour change comes with a test.
- Raise clear exceptions for invalid input rather than returning silent defaults.
- No secrets, tokens or credentials in code, tests or fixtures.

## Off limits for agents
- `.github/` (CI), `CODEOWNERS`, `.claude/`, `.mcp.json`, and this file: changes need a human.
- Dependency lock files and anything that changes how the project is built or deployed.
