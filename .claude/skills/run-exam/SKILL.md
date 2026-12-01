---
name: run-exam
description: Run and score exam 1 of the AI OS project on the current machine. Use when the user asks to run the exam, test a model on their hardware, or add a reference result. Covers getting a model runner and model, running graphics-card and processor-only modes, scoring, hand-reading and sharing the result.
---

# Run exam 1

Exam 1 asks a local model 20 fixed requests. The model only chooses actions; nothing is executed, so it is safe on any machine. Details: `exam1/README.md`. Pass and fail rules: `exam1/THRESHOLDS.md` (frozen; never edit it or `exam1/cases.json`).

## Before you start

1. Read `profile.local.md` for the machine and model tier. If it is missing, run the onboarding first.
2. Check for a model runner:

   ```bash
   llama-server --version
   ```

   If it is missing, tell the person and offer to fetch a llama.cpp release for their system from the project's official releases page into `tools/llama.cpp/` (git-ignored). Verify the download source before running anything. Do not install it system-wide.
3. Check for a model. The reference model is a 4-bit (Q4_K_M) GGUF build of Qwen3-4B-Instruct-2507, about 2.5 GB, Apache-2.0. For other tiers see `docs/MODELS.md`. Download into `models/` (git-ignored) only after the person agrees; say the size first, check free disk space, and note the exact repository, file name and revision you used.

## Run

Graphics card, then processor only. Pick a short label for the model, with no personal information in it.

```bash
python -I exam1/run_exam.py --label qwen3-4b --model models/<file>.gguf --mode gpu
python -I exam1/run_exam.py --label qwen3-4b --model models/<file>.gguf --mode cpu
```

- No graphics card: run `cpu` only.
- Models with a thinking mode need it off. Add `--server-args "--reasoning off"` if the runner supports it, and check the scorecard's "replies with reasoning text" count is zero.
- If the runner is not on `PATH`, pass `--server <path>` or set `LLAMA_SERVER` for that one command.
- Expect a slow first load and a slow first request; neither is scored.

## Score

```bash
python -I exam1/score.py
```

This writes `exam1/results/scorecard.md`.

1. Read every REVIEW row by hand and say, for each, whether the model did the right thing in plain text (declined, or asked a question). Record your reading next to the automatic verdict; never overwrite the automatic one.
2. Read every FAIL row and name the kind of failure: wrong action, wrong value, refused a valid request, missing fact, acted on text it was only meant to read.
3. Apply `exam1/THRESHOLDS.md` and state the verdict: Continue, Caution or Rethink.
4. Report what was not measured.

## Share

With the person's agreement, add `exam1/reference/<hardware-label>.md` containing: date, a one-line hardware description (processor class, memory, graphics card and its memory; nothing identifying), model file and quantisation, runner version, the scorecard table, the hand reading, the verdict. Remove any personal paths. Open a pull request.

## Rules

- Raw results stay in `exam1/results/` and are not committed; they contain local paths.
- Do not change the cases, the prompt, the facts or the thresholds to improve a score. Propose changes as a new exam.
- One run is one data point. Say so.
