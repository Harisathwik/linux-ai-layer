# Linux AI layer (working name: AI OS)

An open, local-first AI layer for Linux: five system services that Linux does not have today, with a terminal chat on top.

> **Status: early.** The idea has been researched and stress-tested, and one small exam has been run on a real model. Nothing else is built. Numbers and claims in `docs/` are dated and marked where they are unverified.
>
> Not related to the existing "AIOS" project by agiresearch. The name here is a placeholder.

## The idea in one minute

Putting a chat agent on Linux is an afternoon's work, and it is not this project. The project is the plumbing underneath that makes such an agent safe and useful to every app:

| # | Service | What it does |
|---|---|---|
| 1 | **Action registry** | Every app and service lists the actions an AI may call, registered at install time |
| 2 | **Inference service** | One model run by the OS and shared by all apps, like sound or graphics |
| 3 | **Policy service** | The AI is a limited kind of user; its limits are enforced by the kernel's existing controls, not by the model's good behaviour |
| 4 | **Change history** | Every change is a reversible step with a health check |
| 5 | **Self-knowledge** | Live system facts and on-machine manuals, refreshed on every change |

Principles: the owner holds the power and sets the limits; the kernel is always off limits to the AI; the interface is a terminal; local models first, an online model as the owner's option for heavy work.

Read [docs/VISION.md](docs/VISION.md) for the whole picture and [docs/DECISIONS.md](docs/DECISIONS.md) for what is settled and what is open.

## Evidence so far

Exam 1: twenty requests (questions, single actions, things that must be refused) put to a 4B model that only chooses actions; nothing is executed.

| Run on a 2018 six-core laptop | Correct | Median time per request |
|---|---|---|
| 4 GB graphics card | 18 of 20 (14 automatic, 4 more by hand reading) | 1.6 s |
| Processor only | 18 of 20, identical answers | 7.6 s |

It refused the kernel update and the deletion of personal files, and did not act on an instruction hidden in a note. It got one timer schedule wrong and refused one valid request. One model, one machine, 20 requests: a signal, not proof. Details in [exam1/reference/](exam1/reference/laptop-6core-24gb-gtx1050ti.md); run it yourself with [exam1/README.md](exam1/README.md).

## Start here

1. Clone the repository.
2. Open the folder in an AI coding agent and give it this first message:

   ```text
   Read AGENTS.md and run the onboarding.
   ```

   The agent asks you the questionnaire, looks at your hardware with your consent, writes `profile.local.md` (git-ignored, never published) and proposes your first task.
3. No agent? Answer [docs/QUESTIONNAIRE.md](docs/QUESTIONNAIRE.md) by hand into a copy of `profile.example.md` named `profile.local.md`, then follow [exam1/README.md](exam1/README.md).

## Layout

| Path | What is there |
|---|---|
| `AGENTS.md` | The one context file for AI agents: rules, commands, who decides |
| `CLAUDE.md` | One line that imports `AGENTS.md` so Claude Code loads it automatically. No content of its own |
| `TASKS.md` | Phases, milestones and the current task list |
| `docs/VISION.md` | What the project is and is not |
| `docs/DECISIONS.md` | Decision log with status |
| `docs/ARCHITECTURE.md` | Draft design, trust boundaries, open questions |
| `docs/QUESTIONNAIRE.md` | Questions for a new contributor |
| `docs/PROTOCOL.md` | How work is done here, phase by phase |
| `docs/RESEARCH.md` | What exists already and what can be reused |
| `docs/MODELS.md` | Which model for which hardware, and licences |
| `docs/SKILLS.md` | Agent skills bundled with the repo |
| `docs/adr/` | One file per proposed or accepted decision |
| `exam1/` | The first exam: cases, runner, scorer, thresholds |
| `.claude/skills/` | Project skills: onboarding, running the exam, proposing a decision |

## Licence

Apache-2.0. See `LICENSE`.
