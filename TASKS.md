# AI OS — Tasks

Phase gates: `docs/PROTOCOL.md`. Status: `todo` · `doing` · `blocked` · `done` · `waived`.
Parallel group (`P1`, `P2`…): tasks in the same group touch disjoint files and can run at the same time.

## Phase checklist

| # | Phase | Status | Artifact | Gate notes |
|---|---|---|---|---|
| 0 | Scaffold | done | this repo | |
| 1 | Discuss | doing | `docs/VISION.md`, `docs/DECISIONS.md` | Owner has confirmed the five-service definition; contributor input still wanted |
| 2 | Architecture | todo | `docs/ARCHITECTURE.md` + `docs/adr/` | Draft exists; not approved. Needs review by someone with Linux systems experience |
| 3 | Plan | todo | this file | |
| 4 | Implement | todo | code | Only the exam exists |
| 5 | Test | todo | test plan | |
| 6 | Debug | todo | root causes below | |
| 7 | Review | todo | findings below | |
| 8 | Release | todo | runbook | |
| 9 | Security review | todo | security review document | |
| 10 | Retro | todo | notes | |

## Milestone M0 — Onboarding (each new contributor)

| ID | Task | Acceptance criteria | Group | Owner | Status |
|---|---|---|---|---|---|
| T0.1 | Answer the questionnaire | `profile.local.md` exists, follows `profile.example.md`, is not tracked by git | P1 | contributor + agent | todo |
| T0.2 | Get a model runner and a model for your tier | `llama-server` starts; a GGUF from the Tier list in `docs/MODELS.md` is on disk | P1 | contributor + agent | todo |
| T0.3 | Run exam 1 on your machine | A `.jsonl` per mode in `exam1/results/`, scored by `score.py` | P2 | agent | todo |
| T0.4 | Share the result | A pull request adding `exam1/reference/<hardware-label>.md` with hardware line, scorecard and hand reading of REVIEW rows; no personal paths | P2 | contributor | todo |
| T0.5 | Read the decisions and challenge them | For each "Proposed" row in `docs/DECISIONS.md` you disagree with, an ADR in `docs/adr/` | P1 | contributor | todo |

## Milestone M1 — Proof (in this order)

| ID | Task | Acceptance criteria | Group | Owner | Status |
|---|---|---|---|---|---|
| T1.1 | Exam 1 on the graphics card | Scored, reference result committed | | owner | done |
| T1.2 | Exam 1 processor-only and on a second model | Scored; speed on the 16 GB no-card floor known | | owner | doing: processor-only done on the laptop (7.6 s median); second model and a real floor machine still to do |
| T1.3 | Publish the numbers | A short public post with method, results and failures; note who responds | | owner | todo |
| T1.4 | Bench: about 10 actions, 50 tasks | Thresholds frozen first; covers filling values, refusals and hidden instructions; forced output structure in place | | TBD | todo |
| T1.5 | Safety and undo demo on 5 to 10 real actions | In a throwaway virtual machine: the AI cannot break the system, and undo restores it; filmed | | TBD | todo |
| T1.6 | Decide whether to grow it into the full layer | Decision recorded in `docs/DECISIONS.md` | | owner | todo |

## Review findings

| ID | Sev (P0–P3) | Finding | Fix / ticket | Status |
|---|---|---|---|---|

## Root causes (debug log)

| Date | Symptom | Root cause | Fix | Regression test |
|---|---|---|---|---|

## Waivers

| Date | Gate | Reason | By |
|---|---|---|---|
