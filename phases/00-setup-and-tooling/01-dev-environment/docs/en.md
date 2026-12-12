# 01 — Dev environment that does not fight you

## The problem

Half of "AI is hard" is actually "my environment is broken": wrong Python,
missing git, a package installed into the wrong interpreter. This lesson
gives you a setup you can verify in one command and rebuild anywhere.

## Build It

You need four things, and you should be able to *prove* each one:

| Tool | Why | Verify |
| --- | --- | --- |
| Python 3.10+ | Every mechanism in this curriculum | `python3 --version` |
| pip | Installing the few libraries we use later | `pip --version` |
| git | Clone, branch, and undo experiments | `git --version` |
| An editor | VS Code or similar, with Python support | Open a `.py` file, run it |

```mermaid
flowchart LR
    A["🐍 Python 3.10+"] --> V{"check_env.py<br/>all green?"}
    B["📦 pip"] --> V
    C["🌿 git"] --> V
    V -- yes --> D["🚀 Start Phase 01"]
    V -- no --> E["🔧 Fix the named tool"] --> V
```

The habit that matters more than any tool: **one virtual environment per
project**, so experiments never break each other.

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install --upgrade pip
```

## Use It

Run the checker that ships with this lesson:

```bash
python3 code/check_env.py
```

It prints your Python version and path, confirms git and pip exist, and
exits non-zero if anything is missing — the same pattern CI uses.

## Failure modes

- **`python` vs `python3`** — on many systems `python` is missing or ancient.
  This curriculum always says `python3`.
- **Installing into the wrong interpreter** — if `pip list` and your code
  disagree, you are not in the venv you think you are. Check
  `which python3`.
- **Admin installs** — never `sudo pip install`. A venv needs no admin.

## Check yourself

Take `quiz.json`. You can now: verify your environment in one command,
create and activate a venv, and explain why per-project environments exist.
