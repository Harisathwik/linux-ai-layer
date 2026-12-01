# Architecture (draft, not approved)

Last updated 2026-12-01. This is a starting point for discussion. It passes the Architecture gate only after review by the project owner and at least one person with Linux systems experience, and after each real choice has an ADR in `docs/adr/` listing alternatives.

## Problem

Goals:
- An owner can ask their Linux machine questions about itself and have it make changes, from a terminal, with a local model on a 16 GB machine without a graphics card.
- The AI cannot exceed limits the owner set, whatever it is told or reads.
- Every change can be previewed and undone.
- Other apps can use the same model and expose their own actions.

Non-goals (now): graphical desktop, screen control, a custom-built image, multi-step autonomy by small models, any kernel change.

Success for the first proof: published accuracy and speed on a fixed bench, and a recorded demonstration that the AI could not break a test system and that undo restored it.

## Components

```mermaid
flowchart TD
    U[Owner: terminal chat] --> R[Router]
    R -->|known request| A[Action registry]
    R -->|needs the model| I[Inference service]
    I --> A
    A --> P[Policy service]
    P -->|allowed| X[Action runs in a confined process]
    P -->|denied or needs consent| U
    X --> H[Change history]
    H -->|health check fails| H2[Roll back]
    K[Self-knowledge] --> R
    K --> I
```

| Component | Job | Runs as | Notes |
|---|---|---|---|
| Chat front end | Terminal interface, prefixes for modes | Owner's user | Thin |
| Router | Matches known requests without the model; chains steps | Unprivileged service | Keeps the model out of the common path |
| Inference service | Loads one model, serves requests from the router and from other apps with permission | Unprivileged service | llama.cpp server behind it; loads on demand, unloads when idle |
| Action registry | Catalogue of typed actions: values, risk computed from the actual values, preview, undo | Unprivileged service | The model sees a few meta-actions (find, run, undo), not the whole catalogue |
| Policy service | Turns the owner's dial settings into capabilities and kernel rules; grants or denies; asks for consent | Small privileged service | The only privileged part; refuses to start if enforcement is not actually working |
| Change history | Append-only record; snapshot before, health check after, roll back | Privileged, outside the AI's reach | An undo is a new entry |
| Self-knowledge | Live facts and searchable manuals, refreshed by package-manager hooks | Unprivileged service | Looked up at request time |

## Request flow (one action)

1. Owner types a request.
2. Router tries a direct match. If none, it sends the request, the relevant facts and the action list to the model with forced output structure.
3. The model returns one action with values, a question back to the owner, or a refusal.
4. Code validates the action and values against the registry. Invalid output is rejected, not repaired by guessing.
5. Policy service checks the action against the owner's limits. In manual mode the owner sees a preview and decides.
6. The action runs in a process confined to what that action needs.
7. Change history records it, runs the health check and rolls back on failure.
8. The result reported to the owner comes from inspecting the system, not from the model.

## Trust boundaries and threats

| Boundary | Threat | Planned answer |
|---|---|---|
| Text the AI reads (files, logs, web, tool output) | Instructions hidden in content | Treated as data; actions triggered while reading untrusted content need consent; tested in every bench |
| Model output | Wrong action, wrong value that looks valid, false claim of success | Forced structure, validation in code, preview, undo, results checked by inspection |
| AI to system | Exceeding the owner's limits | Kernel-enforced confinement per action; policy service separate from the model's process |
| AI to its own controls | Editing limits or erasing the record | Policy and change history are outside the AI's reach |
| Online model | Content leaving the machine; a remote model proposing harmful actions | Owner opt-in, visible indicator and log; online models get the same local limits |
| Other apps using the inference service | One app starving others or reading another's requests | Per-app permission, quotas, isolation of requests |
| Supply chain | A tampered model or action pack | Pinned versions, checksums, signed packs (to be designed) |

## Failure modes

| Failure | Behaviour wanted |
|---|---|
| Model unavailable or too slow | Router still answers known requests; the owner is told |
| Enforcement not available on this kernel | Policy service refuses to start; AI stays in observe mode |
| Health check fails after a change | Automatic roll back, owner told what was reverted |
| Snapshot not possible on this file system | Actions that need one are refused or need explicit consent |
| Online connection lost mid-task | Pause and ask |
| The AI layer itself is broken | The system boots and works without it |

## Open questions

See the last section of `DECISIONS.md`. The largest unknowns are the enforcement mechanism for the privileged piece, the snapshot base, and how apps register actions across distributions.
