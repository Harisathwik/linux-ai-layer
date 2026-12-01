---
name: onboard
description: Onboard a new contributor to the AI OS project. Use when profile.local.md is missing from the repo root, when the user says "run the onboarding", or when they ask to redo their profile. Runs the questionnaire, records hardware and preferences locally, and proposes a first task.
---

# Onboard a contributor

The project was shaped around one person's machines and goals. Your job is to learn this person's, so later work fits them. Nothing here is built or installed without their say-so.

## Steps

1. **Orient yourself.** Read `README.md`, `AGENTS.md`, `docs/VISION.md` and `docs/DECISIONS.md`. Do not summarise them back at length; one short paragraph on what the project is and where it stands is enough.
2. **Say what will happen.** Tell the person you will ask a few groups of questions, that answers stay in a local file that is never published, and that they can skip any question.
3. **Ask** the sections of `docs/QUESTIONNAIRE.md` one at a time. Plain language. Wait for answers. Do not ask what they already told you.
4. **Detect hardware with consent.** Offer to run the read-only commands listed in section 2 of the questionnaire for their operating system. Show what you found. Run nothing that installs or changes anything.
5. **Write `profile.local.md`** in the repo root using the layout of `profile.example.md`. No passwords, keys or tokens.
6. **Confirm it is ignored:**

   ```bash
   git check-ignore -v profile.local.md
   ```

   If that prints nothing, stop and fix `.gitignore` before going on.
7. **Read it back.** Summarise the profile in a few lines. Mark anything you guessed as a guess. Ask what is wrong or missing, and correct the file.
8. **Map to a model tier.** Using `docs/MODELS.md`, name the tier for their main machine and the model to try first. Say plainly if the machine is below the supported floor (16 GB memory) and what that means.
9. **Collect their views.** For each decision they disagreed with in section 5, offer to write it up with `.claude/skills/propose-decision/SKILL.md`. Their experience is wanted, especially on the questions listed at the end of `docs/DECISIONS.md`.
10. **Propose the first task.** Normally Milestone M0 in `TASKS.md`: get a model runner and a model, then run exam 1 (`.claude/skills/run-exam/SKILL.md`). Wait for a yes before starting it.

## Rules

- One group of questions per message.
- Never commit `profile.local.md` or paste its contents into tracked files, issues or pull requests.
- If the person mentions an employment or study agreement that may restrict contributions, tell them to check it before contributing code, and record that the check is pending.
- Do not download models or tools during onboarding unless asked.
