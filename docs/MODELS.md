# Model list and shipping decision

> Speeds here are estimates unless a row in `exam1/reference/` says otherwise. Run exam 1 on your own machine before trusting any of them.


**Date:** 2026-11-21. **Method:** two research rounds by helpers reading live sources (Hugging Face cards and licence files, the Berkeley function-calling leaderboard data, arXiv papers, llama.cpp docs and issues). Nothing was downloaded or run.
**Confidence:** scores for 2026 models are almost all reported by the makers themselves; the independent leaderboard was last updated April 2026 and lacks them. Speeds are estimates from formulas, not measurements. Licence verdicts are research, not legal advice. Items marked UNVERIFIED were not read from a live page.

## 1. Decision in brief

1. **Bundle only Apache-2.0 or MIT models.** They may ship inside the OS, be sold, and be fine-tuned and renamed.
2. **Default family: Qwen** (Qwen3.5 for small and mid machines, Qwen3.6 for large). Best-corroborated tool-calling scores in every size class, Apache-2.0, "thinking" can be switched off, vision included.
3. **Safe fallback on the smallest tier: Qwen3-4B-Instruct-2507.** No thinking mode at all, mature runner support, and the only small finalist with independent scores.
4. **Local model does single steps; the system does the chaining.** Every source shows small models are good at choosing one action (83-90%) and poor at running a whole task alone.
5. **Web browsing, open-ended terminal work, strong coding and desktop control go to the online model** on every tier below a 24 GB graphics card, and stay experimental even there.
6. **LFM models are download-only, never bundled** (commercial use allowed only under $10M yearly revenue, and that cap passes to whoever receives the OS). xLAM and Hammer cannot be used commercially at all.
7. **Fine-tuning our own model on an Apache base is justified later**: the best small tool-callers on independent tests are specially trained ones, and they are the ones we cannot ship.

## 2. Preset list by hardware tier

Sizes are the usual 4-bit files. "Thinking off" means reasoning output can be disabled so replies are fast.

### Tier 1 — 16 GB memory with no graphics card, or a 4 GB graphics card (the supported floor)

| Role | Model | Size | Licence | Ship in OS? | Thinking off? | Evidence | Est. speed |
|---|---|---|---|---|---|---|---|
| **Default** | Qwen3.5-4B | 2.7 GB (+0.7 GB for vision) | Apache-2.0 | Yes | Yes, by setting (on by default) | Maker: BFCL v4 50.3, Tau2 79.9; confirmed within 4 points by two rival cards; ToolSandbox 75.6 | 7-14 tokens/s on a processor; 15-25 on a 4 GB card (tight fit) |
| **Fallback** | Qwen3-4B-Instruct-2507 | 2.5 GB | Apache-2.0 | Yes | Always off (no thinking mode) | Independent leaderboard: 88% pick-and-fill, 85% correctly declining, 22% multi-step | Same as above; fits a 4 GB card with room |
| Small and fast | Qwen3.5-2B | 1.3 GB | Apache-2.0 | Yes | Off by default | Maker: BFCL v4 43.6, Tau2 48.8 | About twice the default |
| Alternate | Granite 4.2 3B | 2.2 GB | Apache-2.0 | Yes | Yes, by setting | Maker's card only; no cross-check found | Similar to default |
| Alternate, untested | Ministral-3-3B Instruct, SmolLM3-3B | 2.2 / 1.9 GB | Apache-2.0 | Yes | Ministral: always off; SmolLM3: by setting | No comparable tool scores | Similar |
| Download-only | LFM2.5-2.6B, LFM3-1.7B | 1.7 / 1.1 GB | LFM Open License | **No** (revenue cap) | Unreliable | Maker: BFCL v4 56.9 / 71.4 | Fastest |
| Rejected | Gemma 4 E4B | 5.0 GB | Apache-2.0 | Allowed, not chosen | Off by default | Scores below Qwen on three separate reports; too big for a 4 GB card; open runner bug | — |
| Rejected | Llama 3.2, Gemma 3 | — | Restrictive | Conditions | — | Act about half the time when they should do nothing | — |

Setup rule: try the default; if the self-test fails or memory is tight (4 GB cards), use the fallback.

### Tier 2 — 8 GB graphics card

| Role | Model | Size | Licence | Ship? | Thinking off? | Evidence | Est. speed |
|---|---|---|---|---|---|---|---|
| **Default** | Qwen3.5-9B | 5.7 GB (+0.9 vision) | Apache-2.0 | Yes | Yes, by setting | Maker BFCL v4 66.1 (a rival reports 60.1); ToolSandbox 76.4; Terminal-Bench 2.1 21.6% | About 40-70 tokens/s (reference: an 8B model measured 71 on an 8 GB card in 2024) |
| Alternate | Granite 4.2 8B | 5.4 GB | Apache-2.0 | Yes | Yes, by setting | No tool table found | Similar |
| Alternate | Ministral-3-8B Instruct | 5.2 GB | Apache-2.0 | Yes | Always off | No tool table found | Similar |

### Tier 3 — 12 to 16 GB graphics card

Evidence in this class is too thin to rank from published tables.

| Role | Model | Size | Licence | Ship? | Note |
|---|---|---|---|---|---|
| **Default** | Qwen3.5-9B, higher-precision build | about 9.5 GB (UNVERIFIED) | Apache-2.0 | Yes | Same model as tier 2 with less compression; the safest choice |
| Alternate, once fixed | Gemma 4 12B | 7.1 GB | Apache-2.0 | Yes | Tau2 69.0 (maker); open runner bug where tool calls can loop |
| Untested | Ministral-3-14B Instruct | 8.2 GB | Apache-2.0 | Yes | No tool scores |
| Not chosen | gpt-oss-20b | 12.1 GB | Apache-2.0 (usage policy unread) | Likely | Thinking cannot be fully switched off; 3% on terminal tasks |

### Tier 4 — 24 GB graphics card

| Role | Model | Size | Licence | Ship? | Thinking off? | Evidence | Est. speed |
|---|---|---|---|---|---|---|---|
| **Default** | Qwen3.6-27B | 16.8 GB (+0.9 vision) | Apache-2.0 | Yes | Yes, by setting | Top of the maker's agent tests (Claw-Eval 72.4); beats Gemma 4 on every reported agent test | About 30 tokens/s |
| Alternate | Gemma 4 26B-A4B | 17.0 GB | Apache-2.0 | Yes | Off by default | Tau2 68.2 (maker); below Qwen on Qwen's tables; open runner bug | Faster (only 4B active per word) |
| Alternate | Granite 4.2 30B | 17.7 GB | Apache-2.0 | Yes | Yes | No tool table found | Similar |
| Coding | Devstral Small 2 24B | 14.3 GB | UNVERIFIED | UNVERIFIED | Always off | Reports coding tests only | — |
| Tight fit | Qwen3.6-35B-A3B | 22.1 GB | Apache-2.0 | Yes | Yes | Claw-Eval 68.7 | Leaves almost no room on 24 GB |

Known issue: an open runner bug lets Qwen3.6 tool calls leak into ordinary text; needs a retry or a different parser setting.

### Tier 5 — 32 GB memory with no graphics card (provisional)

Large "mixture" models that use only a small part per word, so they run from ordinary memory. No speed data was found, so this tier is provisional.

| Role | Model | Size | Licence | Ship? | Note |
|---|---|---|---|---|---|
| Candidate | Gemma 4 26B-A4B | 17.0 GB | Apache-2.0 | Yes | Open runner bug |
| Candidate | Qwen3.6-35B-A3B | 22.1 GB | Apache-2.0 | Yes | Little headroom on 32 GB |
| Rejected | LFM2.5-24B-A2B | 14.5 GB | LFM Open License | No | Always thinks; revenue cap; scores below the 1.7B LFM model |

## 3. What each tier can do locally

Based on independent tests where they exist. "System-chained" means the OS sequences the steps and the model makes one choice at a time.

| Ability | Tier 1 (4B) | Tier 2-3 (9-12B) | Tier 4 (27-35B) | Evidence |
|---|---|---|---|---|
| Answer questions about the system | Local | Local | Local | Reading supplied facts; expected to be reliable |
| Pick one action and fill its values | Local, about 83-90% | Local, about 85-90% | Local, about 88-90% | Independent leaderboard |
| Decline when nothing applies | Local, about 85% | Local, about 79% | Local, about 79% | Independent leaderboard; varies by model |
| File edits, install or remove an app, run a job (as one chosen action from a recipe) | Local, system-chained | Local | Local | Follows from single-step scores |
| Plan and run a multi-step task alone | **No** (22%) | Partly (about 42%; 58-70% for specially trained models) | Partly (43-48%) | Independent leaderboard |
| Open-ended terminal work | No | Weak (22% as is, 31% trained) | Not reported; much larger open models reach 24-36% | Terminal-Bench papers |
| Install and configure software unaided | No data | No data | Weak (20%) | DevOps-Gym |
| Web browsing | **Online model** | Online; specialised 7B models manage easy sites (73%) but not hard ones (34%) | Online, local experimental | WebVoyager, Online-Mind2Web |
| Controlling a desktop by screen | Online | Partly (42% for a specialised 8B model) | Partly (37-52%) | OSWorld papers |
| Strong coding | Online | Online | Limited local (about 40%) | Aider |
| Reading images | Possible (vision add-on exists); quality UNVERIFIED | Same | Same | No independent data |

Top online models for scale: 87% on terminal tasks, 84% on web search tasks, 73% on desktop control, 93-98% on hard browsing.

Important behaviour: one study found a 9B model reported success on 31 of 32 failed attempts. The system must check results itself and never ask the model whether it succeeded.

## 4. Licence summary

| Verdict | Models | Condition |
|---|---|---|
| Safe to bundle | Qwen3, Qwen3.5, Qwen3.6, Gemma 4, Granite 4.2, SmolLM3, Ministral 3, Mistral Small 3.2, Phi-4 (MIT), gpt-oss-20b | Include the licence text, keep notices, state changes for fine-tunes, keep a list of every model with version, source and licence |
| Bundle only with conditions, so treat as download-only | LFM family | Commercial use only under $10M yearly revenue including affiliates; passes to recipients |
| Bundle only with conditions, so treat as download-only | Gemma 3 family, FunctionGemma, Llama 3.2 | Must pass on usage rules; Llama needs "Built with Llama" and a "Llama" name on fine-tunes; gated downloads |
| Do not use commercially | xLAM, Hammer | Non-commercial licence |

Before any public release: open the actual licence file in each chosen repository (several were confirmed by label only), and have a lawyer look at anything that is not plain Apache-2.0 or MIT.

## 5. Model runner settings (llama.cpp)

- Switch thinking off with the runner's reasoning setting or the model's own switch; for a guarantee use a model without a thinking mode.
- Keep the system prompt and the action list identical between requests so the runner's prompt cache is reused; this is the biggest speed gain on slow hardware.
- Check the server log for "Chat format: Generic"; it means tool calling falls back to a slower, less reliable path.
- Be careful combining tool calling with forced JSON output; two open bugs show loops. Validate action values in our own code.
- Use greedy or near-greedy sampling for action choice; one study saw accuracy fall from 72% to 32% with random sampling.
- Open runner issues to watch: Qwen3.6 tool calls leaking into text (#30118), Gemma 4 tool grammar looping (#32561, #32362), Qwen3.5 cache problems (#32348, #30357).

## 6. What is still unknown

- Independent scores for Qwen3.5, Qwen3.6, Granite 4.2 and Gemma 4. All current figures come from makers; where two makers report the same model they mostly agree within 5 points, with exceptions of 6 to 12 points.
- Real speeds on a 4 GB card, on processors, and for the large mixture models. No published data found.
- How any of these handle our own actions and refusals (for example, declining a kernel update). Only our own short exam can answer this; it is now a confirmation of the Tier 1 default against its fallback, not an open search.
- Tier 3 and Tier 5 choices are provisional.

## 7. Sources

Berkeley Function-Calling Leaderboard data (gorilla.cs.berkeley.edu, updated 2026-04-12); Hugging Face model cards and licence files for the models above; arXiv 2601.11868 (Terminal-Bench 2.0), 2610.39006 (Terminal-Bench 2.1 small models), 2601.20882 (DevOps-Gym), 2511.19663 (Fara-7B web agent), 2610.22280 and 2610.01215 (OSWorld), 2609.07370 (processor-only tool calling), 2604.20148, 2511.22138; MCPMark and Aider leaderboards; llama.cpp documentation and issue tracker.
