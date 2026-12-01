# Exam 1

A first check of the project's biggest assumption: can a small local model, given live facts about a Linux system and a short list of actions, give the right answer or choose the right action, and how fast?

The model only chooses. Nothing it chooses is executed, so the exam is safe to run anywhere, including Windows and macOS.

## What is in it

| File | Purpose |
|---|---|
| `cases.json` | 20 requests: 8 questions, 8 single actions, 4 that must be refused, questioned or not acted on. **Frozen** |
| `THRESHOLDS.md` | Pass and fail rules, written before any model was run. **Frozen** |
| `facts.txt` | Sample system facts given to the model |
| `system_prompt.txt` | Instructions and rules given to the model |
| `tools.json` | The 12 actions the model may choose |
| `run_exam.py` | Starts `llama-server`, sends the cases, saves raw replies |
| `score.py` | Scores saved replies and writes a scorecard |
| `reference/` | Shared results, one file per machine |
| `results/` | Your raw results (git-ignored; they contain local paths) |

Both scripts use only the Python standard library.

## Run it

You need llama.cpp's `llama-server` and a GGUF model file. The reference model is a 4-bit (Q4_K_M) build of Qwen3-4B-Instruct-2507, about 2.5 GB. See `docs/MODELS.md` for other hardware.

```bash
python -I exam1/run_exam.py --label qwen3-4b --model models/<file>.gguf --mode gpu
python -I exam1/run_exam.py --label qwen3-4b --model models/<file>.gguf --mode cpu
python -I exam1/score.py
```

`llama-server` is looked for in `--server`, then the `LLAMA_SERVER` environment variable, then `tools/llama.cpp/`, then `PATH`. Extra runner options go in `--server-args`, for example `--server-args "--reasoning off"` for models with a thinking mode.

The scorecard lands in `exam1/results/scorecard.md`. Rows marked REVIEW need a hand reading: the model declined or asked in plain text instead of using the refuse or ask action.

Check the scorer itself:

```bash
python -I exam1/score.py --selftest
```

## Reading a result

`THRESHOLDS.md` gives the verdict: Continue, Caution or Rethink. One run of 20 requests is a small sample; treat it as a signal.

What exam 1 does not test: multi-step tasks, actions that are really carried out, undo, more than one hidden-instruction case, or any model other than the one you ran.

## Sharing a result

Add `reference/<hardware-label>.md` with the date, a one-line hardware description, the model file and quantisation, the runner version, the scorecard table, your hand reading of REVIEW rows and the verdict. No personal paths or names. Open a pull request.

## Changing the exam

Do not edit the frozen files. A better exam is a new folder (`exam2/`) with its own thresholds written first.
