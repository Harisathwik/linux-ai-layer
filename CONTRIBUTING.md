# Contributing

This is an early project with a small group. The process is light, but three things are firm.

1. **Start with the onboarding.** See "Start here" in `README.md`. Your answers stay in `profile.local.md`, which is never committed.
2. **Decisions change through ADRs.** `docs/DECISIONS.md` shows what is Settled, Proposed or Open. To change or add one, write an ADR in `docs/adr/` and open a pull request. The project owner accepts or declines.
3. **Work on a branch and open a pull request.** The project owner merges to `main`. No force-pushes.

## Before you open a pull request

```bash
python -I exam1/score.py --selftest
python -I -m py_compile exam1/run_exam.py exam1/score.py
git status
git diff --cached --stat
```

Check that nothing personal or large is staged: no `profile.local.md`, no raw results, no model files, no local paths in documents.

## What is most useful right now

- Running exam 1 on your hardware and sharing the result (`exam1/README.md`).
- Answering the "questions for someone with Linux systems experience" at the end of `docs/DECISIONS.md`, from practice.
- Reviewing `docs/ARCHITECTURE.md`, especially the trust boundaries.

## Working with AI agents

Agents read `AGENTS.md`. They follow `docs/PROTOCOL.md`, commit only when asked, and treat their own recommendations as suggestions until a person accepts them.

## Check your agreements

If you are employed or studying, check that your agreement allows open-source or side work before contributing code.
