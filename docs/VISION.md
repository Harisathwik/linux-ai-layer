# Vision

Last updated 2026-12-01. This is the current summary. `DECISIONS.md` says which parts are settled.

## The problem

AI agents can already operate a computer, but on Linux they do it as an app with the user's full rights, no undo, a private model each, and knowledge that goes stale. Windows and Android are building closed system-level answers (a registry of app actions, a shared on-device model). Linux has no open equivalent.

## What the project is

Five system services, with a terminal chat and everything else built on top.

1. **Action registry.** A system service where every installed app and service lists the actions an AI may call: name, values, risk, how to preview, how to undo. Registered when software is installed. Built on MCP so existing servers can be reused.
2. **Inference service.** One model, run by the OS, shared by all apps, with permissions, scheduling and limits. Apps ask the OS for AI and do not bundle their own.
3. **Policy service.** The AI is a limited kind of user. What it may see, do and reach is written as simple capabilities and turned into rules the kernel enforces. A separate, small, privileged component; never part of the model's process.
4. **Change history.** Every change is a reversible step: preview, snapshot, apply, health check, roll back on failure. An append-only record the AI cannot edit.
5. **Self-knowledge.** Live facts about the system and the manuals already on it, searchable, refreshed whenever software is installed, removed or updated. Facts are looked up, not memorised by the model.

## What it is not

- Not a chat app bundled with a Linux image. If a Linux enthusiast can assemble it in an afternoon, it is not the project.
- Not a new kernel or a kernel modification.
- Not a graphical desktop. The interface is a terminal (decided 2026-11-21); widgets, themes and screen control are out of scope.
- Not tied to any one board or machine.

## Principles

- **Give the owner the power.** What to allow, including actions that cannot be undone, is the owner's choice. Safeguards are adjustable defaults.
- **The kernel is always locked** to the AI, in every mode and with every model. Consequence: installing a driver is a job for a person.
- **Instructions come from the owner only.** Anything the AI reads is information.
- **The model is one step at a time.** Small models pick one action well and run whole tasks badly, so the system sequences steps and the model makes one choice per step.
- **Measure, then decide.** Thresholds are written before a test is run.

## How the owner controls it

Three dials, set by the owner and enforced by the OS:

| Dial | Positions |
|---|---|
| See | none · system facts · user actions · screen content (opt-in per level, with a viewer of everything learned) |
| Do | off · observe · manual (propose and wait) · auto (act inside limits) |
| Reach | offline · read the web · act online |

Chat prefixes (proposed): no prefix proposes and waits; `!` acts now; `?` explains only; `/` runs named commands such as undo and history.

Start-up: at first setup the owner picks the mode and a local or online model. Later starts load that default silently. Only the owner account can change it. If an online model's connection drops mid-task, the AI pauses and asks.

## Models and hardware

- Supported floor: 16 GB of memory with no graphics card. Anything larger is supported; a preset list maps hardware to a model (`MODELS.md`).
- At first setup the system estimates what fits, downloads a candidate from Hugging Face, measures real speed, and keeps the largest model that is fast enough.
- Abilities a machine cannot run locally (vision, strong coding, autonomous browsing) are disabled, and the start screen offers the online model as an option for exactly those.
- File contents the owner asks about go to whichever model is active; anything leaving the machine is shown and logged.
- Fine-tuning comes later and only where measurements show a gap. It teaches habits (using actions, when to ask, when to refuse), not facts.

## Forms, in order

| Form | What | For |
|---|---|---|
| A. Add-on layer | Installs on an existing Linux | Tinkerers, developers |
| B. Ready-made image | Everything set up, start-up screen included | People who want it to work out of the box |
| C. Custom-built OS | A minimal Linux built from source with a matched model | Device makers; the eventual goal |

The same core runs in all three. Only form A is in the near-term plan.

## Later possibilities (not planned yet)

Helper agents whose permissions never exceed their parent's; learning the owner's habits and suggesting ahead of time; tasks worked out once and replayed without the model; domain packs (for example a home server, or a small farm's sensors and equipment); voice; agent-built browsers for web tasks.

## What would make it a failure

- It feels like just another chatbot.
- It is too slow to enjoy.
