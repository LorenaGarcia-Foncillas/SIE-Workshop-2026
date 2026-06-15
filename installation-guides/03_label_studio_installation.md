# Label Studio - Installation Guide

## What is Label Studio?

Label Studio is an open-source data annotation tool. We will use it during the workshop to annotate radiology reports — creating a ground truth dataset against which we can evaluate our LLM extraction pipeline.

---

## Installation

Label Studio is a Python package. We recommend installing it inside a virtual environment to keep your system clean.

### Step 1: Open a Terminal

- **macOS/Linux:** Open the Terminal app
- **Windows:** Open Command Prompt or PowerShell (or Git Bash)

### Step 2: Create a Virtual Environment

Navigate to a directory where you want to keep your workshop files and create a virtual environment:

```bash
cd ~/Documents
mkdir -p SIE-Workshop-2026
cd SIE-Workshop-2026

python3 -m venv workshop-env
```

> **Windows users:** Use `python` instead of `python3` if `python3` is not recognised.

> **Important:** Label Studio requires **Python 3.10 or later**. If you have multiple Python versions installed and `python3 --version` shows an older one, create the virtual environment using the specific version instead (e.g., `python3.12 -m venv workshop-env`).

### Step 3: Activate the Virtual Environment

**macOS / Linux:**
```bash
source workshop-env/bin/activate
```

**Windows (Command Prompt):**
```cmd
workshop-env\Scripts\activate
```

**Windows (PowerShell):**
```powershell
workshop-env\Scripts\Activate.ps1
```

You should see `(workshop-env)` at the beginning of your terminal prompt.

### Step 4: Install Label Studio

Install Label Studio:

```bash
pip install label-studio
```

This may take a couple of minutes as it installs dependencies.

---

## Starting Label Studio

With your virtual environment activated, run:

```bash
label-studio start
```

This will:
1. Initialise a local database (on first run)
2. Open Label Studio in your web browser at **http://localhost:8080**

### First-Time Setup

1. When prompted, **create an account** (this is a local account, stored only on your machine)
2. You will see the Label Studio dashboard — you're ready to go

---

## Verify Your Setup

Once Label Studio is running in your browser:

1. Click **Create Project**
2. Enter any project name (e.g., "Test Project")
3. You should see the project setup page with options for data import and labelling configuration
4. You can delete this test project afterwards

---

## Stopping Label Studio

To stop the server, go to the terminal where it is running and press `Ctrl+C`.

---

## Starting Label Studio Again Later

Each time you want to use Label Studio, remember to activate the virtual environment first:

**macOS / Linux:**
```bash
cd ~/Documents/SIE-Workshop-2026
source workshop-env/bin/activate
label-studio start
```

**Windows (Command Prompt):**
```cmd
cd %USERPROFILE%\Documents\SIE-Workshop-2026
workshop-env\Scripts\activate
label-studio start
```

**Windows (PowerShell):**
```powershell
cd ~\Documents\SIE-Workshop-2026
workshop-env\Scripts\Activate.ps1
label-studio start
```

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `pip: command not found` | Make sure Python is installed (see [Python guide](00_python_installation.md)) and try `pip3` instead |
| `python3: command not found` (Windows) | Use `python` instead of `python3` |
| Build errors mentioning `setuptools`, `maturin`, or `jiter` | Your Python version is likely too old. Run `python3 --version` and make sure it is 3.10 or later. If you have a newer version installed (e.g., 3.12), recreate the venv with `python3.12 -m venv workshop-env` |
| Installation errors on macOS | Try `pip install --upgrade pip` first, then retry |
| Port 8080 already in use | Run `label-studio start --port 8081` to use a different port |
| Label Studio won't open in browser | Manually go to `http://localhost:8080` in your browser |
| `No module named 'label_studio'` | Make sure your virtual environment is activated |

If you run into any issues, please contact us before the workshop so we can help you get set up.
