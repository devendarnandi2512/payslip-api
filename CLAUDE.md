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

## How we work (follow this for every task, with or without slash commands)
The shortcut is `/sdlc:start <what you want>`, which runs all of these steps with approval checkpoints.

1. **Plan first.** Read this file and the code, then propose a short plan (files to change, tests to add, risks, open
   questions) and **wait for the developer's approval**. Make no edits before approval.
2. **Record the plan.** After approval: create a GitHub issue with the plan using the platform tool `create_issue` (title,
   summary, acceptance criteria, plan, test plan), add the plan to `docs/PLAN.md`, and write an ADR in `docs/adr/` if a
   real decision was made (a choice between alternatives that someone could question later).
3. **Choose who implements.** The developer can implement with you now, or delegate: label the issue `agent` and an
   autonomous agent will open a pull request. If delegating, stop after the issue is created.
4. **Implement on a branch**, never on `main`: `git switch -c <type>/issue-<number>-<short-slug>` (type = `feature`, `fix`,
   `chore` or `docs`). Small, focused commits.
5. **Test.** Add tests for every behaviour change, including error cases, and run the full suite. Do not open a pull
   request with failing tests.
6. **Update the docs in the same change** (see the table below). A code change without its doc change is incomplete.
7. **Open the pull request** (`/sdlc:pr`): push the branch with git, open the PR with the platform tool `open_pr`, body
   `Closes #<number>`, what changed, why, how it was tested, which docs were updated. **A human reviews and merges.** You
   cannot merge or approve, and you must not look for a way around a refusal: say what was refused and what the developer
   can do next.

## Docs to keep current (`docs/`)
| Document | Update it when |
|---|---|
| `docs/PLAN.md` | A plan is approved, or scope changes: add or amend the entry, mark finished work |
| `docs/PROGRESS.md` | Every change merged or ready for review: what was done, what is next, what is blocked |
| `docs/architecture.md` | Components, data flow, interfaces or storage change |
| `docs/adr/NNNN-*.md` | A non-trivial decision is made. ADRs are append-only: supersede, never rewrite |
| `docs/OPEN-QUESTIONS.md` | A question is unresolved (add it) or resolved by an ADR (remove it) |
| `README.md` | How to install, run or use the service changes |
| `CLAUDE.md` | A convention or command changes (propose it in the PR; a human approves it) |

## Conventions
- Small, focused changes; every behaviour change comes with a test.
- Raise clear exceptions for invalid input rather than returning silent defaults.
- No secrets, tokens or credentials in code, tests or fixtures.

## Off limits for agents
- `.github/` (CI), `CODEOWNERS`, `.claude/`, `.mcp.json`, and this file: changes need a human.
- Dependency lock files and anything that changes how the project is built or deployed.
