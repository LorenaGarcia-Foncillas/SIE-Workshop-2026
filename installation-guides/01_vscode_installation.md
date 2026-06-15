# Visual Studio Code - Installation Guide

## What is VS Code?

Visual Studio Code (VS Code) is a free, lightweight code editor. We will use it throughout the workshop to write and run Python scripts.

---

## Installation

### macOS

1. Go to [https://code.visualstudio.com](https://code.visualstudio.com)
2. Click **Download for Mac** (the site auto-detects your OS)
   - If you have an Apple Silicon Mac (M1/M2/M3/M4), select the **Apple Silicon** version
   - If unsure, click the Apple menu > **About This Mac** and check the chip
3. Open the downloaded `.zip` file — it will extract `Visual Studio Code.app`
4. Drag **Visual Studio Code.app** into your **Applications** folder
5. Open VS Code from Applications (or Spotlight: `Cmd + Space`, type "Visual Studio Code")

### Windows

1. Go to [https://code.visualstudio.com](https://code.visualstudio.com)
2. Click **Download for Windows**
3. Run the downloaded `.exe` installer
4. Accept the license agreement and click through the setup wizard
   - **Recommended:** Check "Add to PATH" and "Register Code as an editor for supported file types"
5. Click **Install**, then **Finish**
6. Open VS Code from the Start Menu

### Linux (Ubuntu/Debian)

1. Go to [https://code.visualstudio.com](https://code.visualstudio.com)
2. Download the `.deb` package
3. Open a terminal and run:
   ```bash
   sudo dpkg -i ~/Downloads/code_*.deb
   sudo apt-get install -f
   ```
4. Launch VS Code by typing `code` in the terminal

---

## Recommended Extensions

Once VS Code is open, install the following extensions by clicking the **Extensions** icon in the left sidebar (or pressing `Ctrl+Shift+X` / `Cmd+Shift+X`) and searching for each:

1. **Python** (by Microsoft) — Python language support, debugging, and linting
2. **Jupyter** (by Microsoft) — Run Jupyter notebooks inside VS Code

To install an extension, click on it in the search results and press the **Install** button.

---

## Setting Up Python in VS Code

1. Open VS Code
2. Open the **Command Palette**: `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux)
3. Type `Python: Select Interpreter` and select your Python installation
   - If Python is not installed, follow the [Python installation guide](00_python_installation.md) first

---

## Verify Your Setup

1. Open VS Code
2. Open a terminal inside VS Code: `` Ctrl+` `` (backtick) or **Terminal > New Terminal**
3. Type the following and press Enter:
   ```bash
   python3 --version
   ```
   > **Windows users:** Use `python --version` if `python3` is not recognised.

   You should see something like `Python 3.12.x`

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `code` command not found in terminal (macOS) | Open VS Code, press `Cmd+Shift+P`, type "Shell Command: Install 'code' command in PATH" |
| Python not detected | Make sure Python is installed and restart VS Code |
| Extensions not loading | Check your internet connection and restart VS Code |

If you run into any issues, please contact us before the workshop so we can help you get set up.
