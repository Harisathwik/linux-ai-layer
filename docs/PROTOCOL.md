# Working protocol

How work is done in this repository, by people and by AI agents. It applies to every task bigger than a one-line fix.

```
0 Scaffold → 1 Discuss → 2 Architecture → 3 Plan → 4 Implement → 5 Test → 6 Debug → 7 Review → 8 Release → 9 Security review → 10 Retro
```

Each phase has an artifact and a gate. Do not pass a gate without its artifact. The project owner can waive a gate; record the waiver in `TASKS.md`. Small changes start at phase 4 and still go through 5 and 7.

| # | Phase | Artifact | Gate to leave |
|---|---|---|---|
| 0 | Scaffold | Repository, `AGENTS.md` | Files exist |
| 1 | Discuss | `docs/VISION.md`, `docs/DECISIONS.md`: goals, non-goals, users, constraints, success measures | Owner confirms the problem statement |
| 2 | Architecture | `docs/ARCHITECTURE.md` plus one ADR per real decision | Owner approves; each ADR lists at least two alternatives |
| 3 | Plan | `TASKS.md`: milestones, tasks with testable acceptance criteria, owner, parallel group | Every task has a testable criterion |
| 4 | Implement | Code and tests per task | Lint clean |
| 5 | Test | Test plan; unit, integration and end-to-end for critical paths | Tests green; critical-path coverage stated |
| 6 | Debug | Root cause noted in `TASKS.md` | Reproduce, fix, regression test |
| 7 | Review | Findings rated P0 to P3, resolved or ticketed | No open P0 or P1 |
| 8 | Release | Runbook: install, roll back, configuration | Installed on a clean machine; roll back tested once |
| 9 | Security review | Written review against the threat table in `ARCHITECTURE.md` | No open critical or high finding |
| 10 | Retro | What was learned, in `DECISIONS.md` or an ADR | Recorded |

If a phase does not apply, say why in one line. Do not skip it silently.

## Environment rules

A project never touches the machine's global environment.

| Never | Instead |
|---|---|
| System or user environment variables, shell profile edits | Variables set on the command line or in a git-ignored `.env` |
| Installing Python packages globally | A virtual environment inside the repository (`.venv`) |
| Global installs of project tools | Project-local installs or a `tools/` folder that is git-ignored |
| Running project code as root on your daily machine | A throwaway virtual machine with a snapshot |

Anything that changes a real system (installing, removing, editing system files, sandbox experiments) is tested in a virtual machine first.

Secrets: real values only in the environment or a secret store. Agents check that a variable is set by name and never print its value.

## Git

- Commit and push only when the person you are working with asks.
- Work on a branch; open a pull request; the project owner merges to `main`.
- Never force-push. Never rewrite frozen files.
- Before committing, check that nothing personal or large is staged: `git status` and `git diff --cached --stat`.

## Decisions

- A change to anything in `docs/DECISIONS.md` goes through an ADR in `docs/adr/` (copy `0000-template.md`).
- Record who decided. A suggestion from an agent is a suggestion until a person accepts it.

## Research

Use for any "compare", "investigate" or "what is the best X" question.

1. Frame: restate the question, the decision it feeds and what done looks like. List three to six sub-questions.
2. Breadth: several differently worded searches per sub-question.
3. Depth: open and read primary sources. Snippets are not evidence.
4. Look on purpose where blog posts do not: issue trackers, release notes, changelogs, discussion threads, papers, benchmarks with a stated method.
5. Triangulate: a key claim needs two independent sources or is marked single-source. Date every source. State conflicts.
6. Answer first, then evidence. Separate facts, inferences and opinions.

Never cite a page you did not open. Never present memory as current fact. Put lasting findings in `docs/RESEARCH.md` with the date.

## Debugging

1. Reproduce reliably. No reproduction, no fix.
2. Localise by bisecting. Read the actual error and logs.
3. Inspect with a debugger where one fits, not scattered prints.
4. State the root cause in one sentence before changing code.
5. Minimal fix, plus a regression test when no existing test covers the path.
6. Record the root cause in `TASKS.md` if it changes the design.

## Measuring

- Write the pass and fail thresholds before running a test, then freeze them.
- Report what was not measured as clearly as what was.
- Keep raw results; publish summaries without personal paths.

## Working in parallel

- Tasks in the same parallel group in `TASKS.md` touch disjoint files.
- Agree shared interfaces before splitting work. Parallel workers do not invent interfaces.
- One person integrates and runs the full tests once after merging.

## Production bar

- Validate input at every trust boundary. Least privilege everywhere.
- Structured logs for every action the AI takes.
- Every change has a roll-back path, tested.
- Limits on anything that calls a paid online model.
- Continuous integration runs lint and tests on every push.
- If a choice would only hold up in a weekend prototype, say so before making it.
