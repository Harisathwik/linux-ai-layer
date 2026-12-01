# Skills for AI agents

Skills are short procedure files an AI coding agent loads when a task matches. The ones for this project live in `.claude/skills/`. Agents that do not load skills automatically can read them as ordinary instructions.

## Bundled

| Skill | File | Use |
|---|---|---|
| onboard | `.claude/skills/onboard/SKILL.md` | First session of a new contributor: questionnaire, local profile, first task |
| run-exam | `.claude/skills/run-exam/SKILL.md` | Run and score exam 1 on a machine, and share a reference result |
| propose-decision | `.claude/skills/propose-decision/SKILL.md` | Write an ADR to add or change a project decision |

## Protocols that act as skills

`docs/PROTOCOL.md` holds the delivery loop, environment rules, and the research and debugging methods. Follow it for anything bigger than a one-line fix.

## Useful general capabilities (not bundled)

If your agent has equivalents, these fit the work here. None is required.

| Capability | Where it helps |
|---|---|
| Structured brainstorming before building | Phase 1 and 2: turning an idea into a design a person approves |
| Idea and plan review | Checking demand, the status quo and the smallest useful version |
| Current library documentation lookup | Before using llama.cpp options, Landlock, systemd sandboxing, MCP |
| Test-first development | Phase 4 and 5 |
| Systematic debugging | Phase 6 |
| Security review | Phase 9, and any change to the policy or change-history parts |

## Adding a skill

Add one only when the same multi-step procedure has been needed more than once. One folder, one `SKILL.md` with `name` and `description` in its front matter, and a row in the table above.
