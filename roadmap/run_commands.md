# Slide search: copy-paste commands

Repo: `C:\Users\HaabeelKhalfay\slides`  ·  Venv: `notebook\.venv`

`slide_search.py` needs one package: **pymupdf**. The full `requirements.txt` is for the hackathon notebook (large: torch, tensorflow).

Pick **one** route per shell:

| Route | Creates the venv with | Installs with | Notes |
|---|---|---|---|
| **A. uv** | `uv venv` | `uv pip install` | Fast. A uv venv has **no `pip`**, so `pip install` fails inside it. |
| **B. venv + pip** | `python -m venv` | `pip install` | Standard Python. Works without uv. |

Both routes use the same folder, `notebook\.venv`. If it already exists, skip the "create" step.

---

## PowerShell

Allow the activate script to run (this window only; needed if scripts are blocked):

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Route A: uv

```powershell
# 1. Create (only if notebook\.venv does not exist)
Set-Location C:\Users\HaabeelKhalfay\slides
uv venv notebook\.venv

# 2. Activate
C:\Users\HaabeelKhalfay\slides\notebook\.venv\Scripts\Activate.ps1

# 3a. Install only what the search needs
uv pip install pymupdf

# 3b. Or the full hackathon dependencies (slow)
uv pip install -r C:\Users\HaabeelKhalfay\slides\notebook\requirements.txt
```

### Route B: venv + pip

```powershell
# 1. Create (only if notebook\.venv does not exist)
Set-Location C:\Users\HaabeelKhalfay\slides
python -m venv notebook\.venv

# 2. Activate
C:\Users\HaabeelKhalfay\slides\notebook\.venv\Scripts\Activate.ps1

# 3a. Install only what the search needs
python -m pip install pymupdf

# 3b. Or the full hackathon dependencies (slow)
python -m pip install --upgrade pip
python -m pip install -r C:\Users\HaabeelKhalfay\slides\notebook\requirements.txt
```

### Run the search (after activating)

```powershell
# interactive: type a word, 'clear' wipes the screen, 'q' quits
python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py

# one-shot, or raw output with -r
python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py "vanishing gradient" -n 5
python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py -r gini entropy
```

### All in one

```powershell
# Route A (uv)
C:\Users\HaabeelKhalfay\slides\notebook\.venv\Scripts\Activate.ps1; uv pip install pymupdf; python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py

# Route B (pip)
C:\Users\HaabeelKhalfay\slides\notebook\.venv\Scripts\Activate.ps1; python -m pip install pymupdf; python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py
```

---

## Bash (Git Bash)

### Route A: uv

```bash
# 1. Create (only if notebook/.venv does not exist)
cd /c/Users/HaabeelKhalfay/slides
uv venv notebook/.venv

# 2. Activate
source /c/Users/HaabeelKhalfay/slides/notebook/.venv/Scripts/activate

# 3a. Install only what the search needs
uv pip install pymupdf

# 3b. Or the full hackathon dependencies (slow)
uv pip install -r /c/Users/HaabeelKhalfay/slides/notebook/requirements.txt
```

### Route B: venv + pip

```bash
# 1. Create (only if notebook/.venv does not exist)
cd /c/Users/HaabeelKhalfay/slides
python -m venv notebook/.venv

# 2. Activate
source /c/Users/HaabeelKhalfay/slides/notebook/.venv/Scripts/activate

# 3a. Install only what the search needs
python -m pip install pymupdf

# 3b. Or the full hackathon dependencies (slow)
python -m pip install --upgrade pip
python -m pip install -r /c/Users/HaabeelKhalfay/slides/notebook/requirements.txt
```

### Run the search (after activating)

```bash
# interactive: type a word, 'clear' wipes the screen, 'q' quits
python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py

# one-shot, or raw output with -r
python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py "vanishing gradient" -n 5
python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py -r gini entropy
```

### All in one

```bash
# Route A (uv)
source /c/Users/HaabeelKhalfay/slides/notebook/.venv/Scripts/activate && uv pip install pymupdf && python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py

# Route B (pip)
source /c/Users/HaabeelKhalfay/slides/notebook/.venv/Scripts/activate && python -m pip install pymupdf && python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py
```

---

## Optional short commands

Bash: add to `~/.bashrc`, then run `source ~/.bashrc`:

```bash
alias sv='source /c/Users/HaabeelKhalfay/slides/notebook/.venv/Scripts/activate'
alias sq='python /c/Users/HaabeelKhalfay/slides/roadmap/slide_search.py'
```

PowerShell: add to your profile (open it with `notepad $PROFILE`), then restart the window:

```powershell
function sv { C:\Users\HaabeelKhalfay\slides\notebook\.venv\Scripts\Activate.ps1 }
function sq { python C:\Users\HaabeelKhalfay\slides\roadmap\slide_search.py @args }
```

---

## If something goes wrong

| Error | Fix |
|---|---|
| `No module named 'pymupdf'` | The venv isn't active, or step 3a was skipped. Activate it, then install `pymupdf` (3a). |
| `No module named pip` | You're in a uv venv. Use `uv pip install ...`, or run `python -m ensurepip` once and then `python -m pip install ...`. |
| `uv is not recognized` | Use Route B (venv + pip). |
| PowerShell: "running scripts is disabled" | Run the `Set-ExecutionPolicy` line at the top of the PowerShell section. |
| Not sure which Python is active | `python -c "import sys; print(sys.executable)"` should end in `notebook\.venv\Scripts\python.exe`. |
| Want a pip-based venv but a uv one already exists | `python -m venv --clear notebook\.venv` wipes and recreates it, so you must reinstall every package afterwards. |
