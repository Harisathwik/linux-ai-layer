# Research: what exists and what can be reused

Gathered 2026-11-20 to 2026-12-01 by AI research helpers reading public pages (GitHub, vendor documentation, Hugging Face, Wikipedia). Search engines were not reachable, so coverage is uneven. Code was read, not run. Star counts and dates are as seen on those days. Anything marked UNVERIFIED was not confirmed on a live page. Re-check before relying on any row.

Not checked: assistants shipped by the large Linux distributions (Ubuntu, Fedora, KDE, Deepin, Bluefin), YunoHost, Cosmos, DietPi, Apple's own pages.

## Bottom line

No project was found that combines kernel-enforced limits, undo of system changes, a local model and portability across Linux distributions. Several small projects are converging on parts of it, and Windows and Android ship closed versions of the registry and shared-model ideas. The gap is real and narrower than it first looks.

## Neighbours

| Project | What it is | Distance from this project |
|---|---|---|
| umbrelOS 2.0 | Home-server OS with a built-in MCP server so an agent can install apps and troubleshoot, with permission scoping | Close for home servers; limited to its own app store |
| osModa | NixOS "OS for agents": typed tools, audit ledger, generation rollback | Close in design; solo project; its own shell tools bypass the approval gate |
| HalOS | Arch + KDE with a local assistant, approval tiers, undo log, Btrfs snapshots | Close in shape; limits enforced in app code only; no licence file |
| OpenNeoxOS | Go "OS for agents": capabilities turned into Landlock, network namespace and cgroup rules | Real kernel enforcement; no system undo; Apache-2.0 |
| stereOS | Linux hardened for agents | Details UNVERIFIED |
| Newelle (GNOME) | Desktop assistant with local models, MCP tools, command execution | A desktop app; no undo |
| linux-mcp-server (Red Hat) | Read-only system facts over MCP | A ready piece for self-knowledge |
| Windows on-device agent registry; Android AppFunctions | Apps expose actions to a system agent, with consent and logs | Same idea, closed; Android limits it to approved assistants |
| agiresearch AIOS | Framework that schedules agents' model calls, memory and tools | Does not control the host OS |
| Open Interpreter | Agent that runs code on your machine | Popular and active; no kernel-enforced limits confirmed |

## Lessons from reading two codebases

**HalOS** (action design and undo done well, enforcement weak). Adopt: typed actions that carry a risk computed from the actual values, a preview and an undo token; a plain matcher that handles known requests before the model is called; the model sees three meta-actions (find, run, undo), not the whole catalogue; an append-only log where an undo is a new entry; snapshot before and after, then revert the difference; hardware-tiered model choice. Avoid: permission checks in the same process and account as the model; a raw shell action behind a list of banned patterns; parsing free-text tool calls; snapshotting only the system root; snapshot code tested only with mocks; no measurement of the model's accuracy.

**OpenNeoxOS** (enforcement done well, undo missing). Adopt: capabilities as simple pairs of kind and scope, with empty meaning nothing allowed; one pure function that turns capabilities into the enforcement plan, used for both the pre-check and the enforcement; launching in layers every child process inherits (resource limit, isolated network, file rules); network reach through an OS-run filter of named hosts with no DNS and no default route; refusing to start when enforcement is not working; approvals stored durably and granted per conversation. Avoid: enforcement that depends on an external helper or shell wrappers needing root; approval only at the tool boundary; helper agents whose permissions are not capped at the parent's; unrestricted network by default.

Neither project measures how often its model picks the right action.

## Reusable pieces

| Need | Candidate | Licence | Note |
|---|---|---|---|
| Model runner | llama.cpp server | MIT | Has its own benchmark and a fit tool |
| Shortlisting a model for hardware | llmfit | MIT | Detects hardware, recommends, has a benchmark; estimates only |
| Exact memory need of a model file | gguf-parser-go | MIT | Reads the file's own metadata |
| System facts | linux-mcp-server | UNVERIFIED | Read-only |
| Browser for agents | obscura (Rust, headless, MCP) | Apache-2.0 | Lightpanda is an alternative under AGPL |
| Agent layer for browsing | browser-use | MIT | |
| NixOS option lookup | mcp-nixos | UNVERIFIED | If a NixOS base is chosen |
| Screen control (out of scope now) | Agent S | UNVERIFIED | Needs a vision model |
| Learning from usage (later) | screenpipe | Source-available; commercial use needs a paid licence | |
| Embedded builds | Small unofficial Yocto layers for llama.cpp | UNVERIFIED | Nothing turnkey found |

Design references, not dependencies: Ghosthand (a consent card before an agent drives input: silence means no, separate grants for mouse and keyboard, a panic key, refusal while the screen is locked; it is a consent screen, not enforcement); agent-sudo (a privileged helper that re-checks on the root side, a log that cannot be forged, a dry run that explains its verdict; its author calls it "a seatbelt, not a security boundary"); skills-cli (search first, then load one item, so a large catalogue stays out of the model's context).

## Matching models to hardware

canirun.ai is public code with no licence; it identifies hardware in the browser and estimates by formula. Rules of thumb found there: memory needed is about parameters times bytes per parameter (0.5 at 4-bit) times 1.1 plus 0.5 GB; "fits" if within 85% of the graphics card's memory; speed is roughly memory bandwidth divided by model size times an efficiency factor. It ignores context length. All estimators are weak on processor-only machines and built-in graphics, and none account for AI accelerator chips. Method adopted: estimate to avoid pointless downloads, then measure real speed and keep 15 to 25% memory headroom.

## Not found as a mature open project

- Setting up and running a service from one sentence on any Linux, not tied to one app store.
- Working a task out once, replaying it without the model, and repairing the broken step.
- Undo that combines snapshots with tracking of effects outside the machine.
- An AI layer for custom-built embedded Linux with a matched trained model.
- A maintained leaderboard of small models choosing system actions on modest hardware. Some published figures exist (see `MODELS.md`).
