# Python - Installation Guide

## What is Python?

Python is a widely used programming language in scientific research and data analysis. We will use it throughout the workshop to interact with large language models and process radiology reports. Python is required before installing any of the other workshop tools.

---

## Check if Python is Already Installed

Open a terminal and run:

**macOS / Linux:**
```bash
python3 --version
```

**Windows (Command Prompt or PowerShell):**
```cmd
python --version
```

If you see a version number like `Python 3.12.x`, Python is already installed. If the version is **3.10 or later**, you can skip to [Verify Your Setup](#verify-your-setup). Otherwise, follow the installation steps below.

---

## Installation

### macOS

1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click **Download Python 3.12.x** (or the latest 3.x version)
3. Open the downloaded `.pkg` file and follow the installer prompts
4. Once complete, open **Terminal** and verify:
   ```bash
   python3 --version
   ```

> **Note:** macOS may come with an older version of Python. Always use `python3` (not `python`) to ensure you are using the correct version.

### Windows

1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click **Download Python 3.12.x** (or the latest 3.x version)
3. Run the downloaded installer
   - **Important:** Check the box **"Add python.exe to PATH"** at the bottom of the first screen before clicking Install
4. Click **Install Now** and wait for the installation to complete
5. Open **Command Prompt** or **PowerShell** and verify:
   ```cmd
   python --version
   ```

> **Note:** On Windows, use `python` (not `python3`). If `python` opens the Microsoft Store instead of showing a version number, you need to disable the App Installer alias: go to **Settings > Apps > Advanced app settings > App execution aliases** and turn off the entries for `python.exe` and `python3.exe`.

### Linux (Ubuntu/Debian)

Python 3 is usually pre-installed. Check with:

```bash
python3 --version
```

If not installed, run:

```bash
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv
```

---

## Install pip (Python Package Manager)

pip is used to install Python packages (like Label Studio and the Ollama library). It is included by default with Python 3.4+, but you can verify:

**macOS / Linux:**
```bash
python3 -m pip --version
```

**Windows:**
```cmd
python -m pip --version
```

If pip is not found, run:

```bash
python3 -m ensurepip --upgrade
```

> **Windows users:** Use `python` instead of `python3`.

---

## Verify Your Setup

Open a terminal and run the following commands to confirm everything is working:

**macOS / Linux:**
```bash
python3 --version
python3 -m pip --version
```

**Windows:**
```cmd
python --version
python -m pip --version
```

You should see version numbers for both Python (3.10 or later) and pip.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `python3: command not found` (macOS/Linux) | Install Python using the steps above |
| `python: command not found` (Windows) | Reinstall Python and make sure **"Add python.exe to PATH"** is checked |
| `python` opens the Microsoft Store (Windows) | Disable the App Installer alias (see Windows installation note above) |
| pip not found | Run `python3 -m ensurepip --upgrade` (macOS/Linux) or `python -m ensurepip --upgrade` (Windows) |
| Permission errors when installing packages | Use `pip install --user <package>` or set up a virtual environment (covered in the Label Studio guide) |

If you run into any issues, please contact us before the workshop so we can help you get set up.
