# SpellMe (Windows Setup Guide)

SpellMe is a kid-friendly spelling game built with Python and Pygame.

This README is focused on **Windows setup only**.

## 1) What You Need To Install

Install these first:

1. Python 3.11+ (required)
   - Download: https://www.python.org/downloads/windows/
   - Important during install: check **"Add python.exe to PATH"**.

2. Git (optional, but helpful if you use clone/pull)
   - Download: https://git-scm.com/download/win

3. Visual Studio Code (optional editor)
   - Download: https://code.visualstudio.com/

## 2) Get The Project Locally

Use one method:

1. Download ZIP and extract it
2. Or clone with Git:

```bash
git clone https://github.com/paulPortos/SpellMe.git
```

Then open a terminal in the project root folder.

## 3) Verify Python Installation

Run:

```bash
py --version
```

You should see Python 3.11+.

If this fails, reinstall Python from the link above and ensure PATH was enabled.

## 4) Create A Virtual Environment

Run in project root:

```bash
py -3 -m venv .venv
```

## 5) Activate The Virtual Environment

Use the command for your terminal type:

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Command Prompt (cmd):

```bat
.\.venv\Scripts\activate.bat
```

If PowerShell blocks scripts, run this once in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then run the activate command again.

## 6) Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 7) Run SpellMe

```bash
python src/main.py
```

## 8) Common Setup Problems

## `py` is not recognized
- Python is not installed correctly or not added to PATH.
- Reinstall Python and check "Add python.exe to PATH".

## `pip` is not recognized
- Use:

```bash
python -m pip install -r requirements.txt
```

## Pygame install error
- First upgrade pip:

```bash
python -m pip install --upgrade pip
```

- Then retry:

```bash
pip install -r requirements.txt
```

## 9) Extra Docs

- Folder guide: [docs/folder_structure.md](docs/folder_structure.md)
- Tech stack: [docs/techstack.md](docs/techstack.md)
- Full game spec: [docs/spellme-spec-v1.md](docs/spellme-spec-v1.md)
