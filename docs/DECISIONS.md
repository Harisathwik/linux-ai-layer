# Decisions

Status meanings:
- **Settled**: decided by the project owner. Change only through an ADR the owner accepts.
- **Proposed**: a working choice that is open to challenge. Disagree with an ADR in `docs/adr/`.
- **Open**: not decided.

Dates are when the decision was last confirmed.

## Product

| Topic | Decision | Status | Date |
|---|---|---|---|
| Definition | Five system services; chat and other abilities sit on top | Settled | 2026-11-21 |
| Worth test | Not worth building as "an AI bundled with an OS" | Settled | 2026-11-21 |
| Core principle | Owner holds the power; safeguards are adjustable defaults | Settled | 2026-11-21 |
| Kernel | Always locked to the AI, every mode and model | Settled | 2026-11-21 |
| Interface | Terminal only; no graphical desktop | Settled | 2026-11-21 |
| Eventual goal | Custom-built OS, reached via add-on then ready-made image | Settled | 2026-11-21 |
| Hardware floor | 16 GB memory, no graphics card; anything higher supported | Settled | 2026-11-21 |
| Heavy abilities | Online model where the machine cannot run them locally; disabled abilities offer it at start-up | Settled | 2026-11-21 |
| Start-up | Owner sets mode and model at first setup; later starts load it silently; owner-only changes | Settled | 2026-11-21 |
| Lost connection | Pause the task and ask | Settled | 2026-11-21 |
| File contents | Go to whichever model is active, local or online | Settled | 2026-11-21 |
| Reuse | Existing tools before new code | Settled | 2026-11-21 |
| Order of work | Numbers first, then a safety and undo demo, then decide on the full layer | Settled | 2026-11-21 |
| First piece | Companion to the OS: answer questions about it, speed it up, edit files, run jobs, with undo and enforced limits | Settled | 2026-11-21 |

## Technical

| Topic | Decision | Status | Date |
|---|---|---|---|
| Models bundled | Apache-2.0 or MIT only; Qwen family as default | Settled | 2026-11-21 |
| Model delivery | Preset list per hardware, downloaded from Hugging Face at first setup, exact version pinned and verified | Settled | 2026-11-21 |
| Picking a model | Estimate to shortlist (for example llmfit), then measure real speed with the runner's benchmark | Proposed | 2026-11-21 |
| Model runner | llama.cpp server | Proposed | 2026-11-21 |
| Division of labour | Model does single steps; the system chains them | Proposed | 2026-11-21 |
| Output | Forced structure for actions; values validated in code | Proposed | 2026-12-01 |
| Base OS for the first piece | Debian stable; review a snapshot-first base (for example openSUSE MicroOS, Fedora Atomic, NixOS) before the image stage | Proposed | 2026-11-21 |
| Languages | Python for core, router, actions and bench; policy part in Python first with at most a small Rust helper | Proposed | 2026-11-21 |
| Enforcement | Kernel features already in Linux: Landlock, cgroups v2, namespaces, systemd sandboxing; network through an OS-run filter | Proposed | 2026-11-21 |
| Undo | Per-action undo tokens plus file-system snapshots; trash instead of delete | Proposed | 2026-11-21 |
| Action format | MCP | Proposed | 2026-11-21 |
| Fine-tuning | Not first; only where the bench shows a gap, on an Apache-licensed base | Proposed | 2026-11-21 |
| Testing | Virtual machines for behaviour; real hardware for speed | Settled | 2026-11-21 |
| Custom-built form | Built with an existing build system (Yocto or Buildroot), possibly offered as a layer | Proposed | 2026-11-21 |

## Open

| Topic | Notes |
|---|---|
| Name | "AIOS" is taken by another project |
| When and how to publish results | First candidate: the exam numbers as a short post |
| Who the first user is, besides the owner | No evidence of demand yet |
| Whether the action registry can become a shared standard | Depends on app developers adopting it; building on MCP lowers the barrier |
| Processor-only speed on the 16 GB floor | 7.6 s median on a 2018 six-core laptop processor (2026-12-01). A current 16 GB machine without a graphics card is not yet measured |
| How to handle actions with a wrong but valid-looking value | Seen in exam 1 (a timer with the wrong schedule); preview and undo are the current answer |

## Questions for someone with Linux systems experience

These are the places where the current choices rest on reading, not practice:

1. Is Landlock plus cgroups plus namespaces enough for the policy service, or is a mandatory access control system (AppArmor, SELinux) needed as well?
2. Should the privileged piece be a systemd service with socket activation, a setuid helper, or something else?
3. What is the right snapshot base: Btrfs with snapper, OSTree, A/B images?
4. How should a rolled-back system snapshot treat running databases and the owner's own files?
5. For the custom-built form: Yocto, Buildroot, or a trimmed Debian? What would a device maker expect?
6. How should package-manager hooks keep the self-knowledge index current across distributions?
