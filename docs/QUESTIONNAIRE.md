# Questionnaire for a new contributor

The project so far was shaped around one person's machines, time and goals. This questionnaire collects yours, so that advice and tasks fit you.

**For the agent running this:** ask one section at a time, in plain language, and wait for the answers. Skip what the person already told you. Run the detection commands only after they agree, and show them what you found. Do not ask for or store passwords, keys or tokens. Write the answers to `profile.local.md` using the layout in `profile.example.md`, then read the summary back and ask what is wrong or missing. Never commit that file.

## 1. You and your time

1. What should we call you in notes and commit messages?
2. What is your background? (For example embedded Linux, kernel, systems, web, machine learning.)
3. What do you want from this project: learning, a portfolio piece, a product, helping a friend, something else?
4. How much time can you give, and in what pattern: steady hours, weekends, bursts?
5. Are you here to build, to review and advise, or both?
6. Is there anything in your employment or study agreements that limits open-source or side work? Check before contributing code.

## 2. Your machines

For each machine you might use: what it is, operating system, memory, processor, graphics card and its memory, free disk space, and whether it can be wiped or must stay as it is.

With consent, detect instead of asking.

Linux:

```bash
uname -sr
lscpu | grep -E 'Model name|^CPU\(s\)|Thread|Core'
free -h
df -h / /home 2>/dev/null
lspci | grep -Ei 'vga|3d|display'
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv 2>/dev/null
cat /sys/kernel/security/lsm
findmnt -no FSTYPE /
systemctl --version | head -1
```

Windows (PowerShell):

```powershell
Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors
Get-CimInstance Win32_PhysicalMemory | Select-Object Capacity, Speed
Get-CimInstance Win32_VideoController | Select-Object Name, AdapterRAM
Get-PSDrive -PSProvider FileSystem | Select-Object Name, Free
wsl --list --verbose
```

macOS:

```bash
system_profiler SPHardwareDataType | grep -E 'Model|Chip|Processor|Memory'
df -h /
```

Also ask:
1. Do you have boards or devices to test on (for example Jetson, Rockchip, Raspberry Pi)? Which, and which Linux do they run?
2. Can you run virtual machines? With which tool?
3. Which machine would be your main one for this project?

## 3. Models and online services

1. Do you already run local models? With what (llama.cpp, Ollama, something else)?
2. Is your internet connection fast and unmetered enough to download files of 2 to 20 GB?
3. Do you have access to an online model you would use for heavy tasks? (Name the provider only. Do not share keys.)
4. Are you comfortable with file contents being sent to an online model when you ask about them, or do you want local only?

## 4. How you like to work

1. Which languages are you comfortable in? Which would you like to learn here?
2. Which editor and which AI coding agent, if any?
3. Do you want explanations as work proceeds, or just results?
4. How do you want to talk with the project owner: issues and pull requests, chat, calls?
5. Which parts interest you most: the policy and enforcement side, undo and snapshots, the model and its evaluation, the action registry, packaging a custom OS?

## 5. Your view on the open decisions

Read `docs/DECISIONS.md`. For each row marked Proposed:
1. Do you agree, disagree, or not know?
2. Where you disagree, what would you choose and why?
3. Which of the "questions for someone with Linux systems experience" can you answer from practice?

Disagreements become ADRs (see `.claude/skills/propose-decision/SKILL.md`).

## 6. Limits

1. Is there anything on your machines the project must never touch?
2. Anything you do not want recorded, even in your local profile?

## After the questionnaire

1. Agent writes `profile.local.md` and confirms it is ignored by git.
2. Agent maps the main machine to a tier in `docs/MODELS.md` and names the model to try first.
3. Agent proposes the first task from Milestone M0 in `TASKS.md`, normally running exam 1.
