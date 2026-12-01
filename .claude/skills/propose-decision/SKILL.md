---
name: propose-decision
description: Propose a new project decision or a change to an existing one in the AI OS project. Use when the user disagrees with a row in docs/DECISIONS.md, wants to choose between technical options, or asks to write an ADR.
---

# Propose a decision

Decisions marked Settled in `docs/DECISIONS.md` belong to the project owner. Anyone can propose a change; nobody changes one by editing the table directly.

## Steps

1. Find the row in `docs/DECISIONS.md` this touches, or confirm it is new.
2. Check `docs/adr/` for an existing record on the same topic and build on it.
3. Copy `docs/adr/0000-template.md` to `docs/adr/NNNN-short-title.md` with the next free number.
4. Fill it in:
   - **Context**: the problem and the constraints, in plain words.
   - **Options**: at least two real ones, including the current choice. For each: what it costs, what it risks, what it makes easier.
   - **Evidence**: what was measured or read, with dates and sources. Mark anything not verified.
   - **Recommendation**: one option and the reason.
   - **Who proposes it**, and whether they speak from practice or from reading.
5. Leave the status as Proposed. Do not edit `docs/DECISIONS.md` yet.
6. Open a pull request with the ADR only. The project owner accepts or declines; on acceptance the same pull request updates `docs/DECISIONS.md`.

## Rules

- Rule 1 in `AGENTS.md` (the kernel is off limits to the AI) is not open to proposals that weaken it.
- A recommendation from an agent is a suggestion until a person accepts it. Say whose view each statement is.
- If the proposal rests on a claim about a tool or library, open its current documentation first.
