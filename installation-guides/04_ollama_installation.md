# Ollama - Installation Guide

## What is Ollama?

Ollama is a tool that lets you run open-source large language models (LLMs) locally on your own computer. During the workshop, we will use Ollama to run models for extracting structured data from radiology reports.

---

## Installation

### macOS

1. Go to [https://ollama.com/download](https://ollama.com/download)
2. Click **Download for macOS**
3. Open the downloaded `.zip` file
4. Drag **Ollama.app** into your **Applications** folder
5. Open Ollama from Applications
   - On first launch, you may need to approve it in **System Settings > Privacy & Security**
6. Ollama will appear as an icon in your menu bar (top-right of screen) — this means the server is running

### Windows

1. Go to [https://ollama.com/download](https://ollama.com/download)
2. Click **Download for Windows**
3. Run the downloaded installer and follow the prompts
4. Once installed, Ollama will run in the system tray

### Linux

Open a terminal and run:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Start the Ollama server:

```bash
ollama serve
```

---

## Download a Model

Once Ollama is installed and running, open a terminal and download a model. We recommend starting with a small model to test your setup:

```bash
ollama pull llama3.2:1b
```

This downloads the Llama 3.2 1B model (~1.3 GB). It may take a few minutes depending on your internet connection.

> **Note:** During the workshop, we will discuss which model(s) to use for the project. You do not need to download additional models beforehand.

---

## Verify Your Setup

### Test from the command line

Run an interactive chat to confirm the model works:

```bash
ollama run llama3.2:1b
```

Type a message (e.g., "Hello, how are you?") and press Enter. You should get a response from the model. Type `/bye` to exit.

### Test the API

Ollama also provides a local API. In a separate terminal, run:

**macOS / Linux:**
```bash
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:1b",
  "prompt": "What is a radiology report?",
  "stream": false
}'
```

**Windows (PowerShell):**
```powershell
Invoke-RestMethod -Uri "http://localhost:11434/api/generate" -Method Post -Body '{"model":"llama3.2:1b","prompt":"What is a radiology report?","stream":false}' -ContentType "application/json"
```

You should receive a JSON response with the model's output.

---

## Using Ollama from Python

During the workshop, we will call Ollama from Python scripts. You can install the official Python library in your virtual environment:

**macOS / Linux:**
```bash
source ~/Documents/SIE-Workshop-2026/workshop-env/bin/activate
pip install ollama
```

**Windows (Command Prompt):**
```cmd
%USERPROFILE%\Documents\SIE-Workshop-2026\workshop-env\Scripts\activate
pip install ollama
```

**Windows (PowerShell):**
```powershell
~\Documents\SIE-Workshop-2026\workshop-env\Scripts\Activate.ps1
pip install ollama
```

Quick test in Python:

```python
import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[{"role": "user", "content": "What is a radiology report?"}]
)
print(response["message"]["content"])
```

---

## Useful Commands

| Command | What it does |
|---|---|
| `ollama list` | Show all downloaded models |
| `ollama pull <model>` | Download a model |
| `ollama run <model>` | Start an interactive chat with a model |
| `ollama rm <model>` | Delete a downloaded model |
| `ollama serve` | Start the Ollama server (Linux only; macOS/Windows auto-start) |
| `ollama show <model>` | Show details about a downloaded model (parameters, size, etc.) |

### Browse Available Models

To see what models are available to download, you can:

- **Ollama model library:** Visit [https://ollama.com/library](https://ollama.com/library) to browse all available models, filter by size, and see documentation for each one.
- **Search from the terminal:** Run `ollama search <keyword>` to find models by name (e.g., `ollama search llama`).

---

## System Requirements

- **RAM:** At least 8 GB recommended (small models like Llama 3.2 1B will run on most machines; larger models require more memory)
- **Disk space:** Models range from ~1 GB to 40+ GB depending on size
- **GPU:** Not required, but a compatible GPU will speed up inference significantly

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `ollama: command not found` | Make sure Ollama is installed and restart your terminal. On macOS, open the app first |
| Model download is slow | This depends on your internet speed. Try during off-peak hours |
| `Error: model not found` | Run `ollama pull <model_name>` to download it first |
| Connection refused on port 11434 | Make sure the Ollama server is running (open the app on macOS/Windows, or run `ollama serve` on Linux) |
| Out of memory errors | Try a smaller model (e.g., `llama3.2:1b`) or close other applications |

If you run into any issues, please contact us before the workshop so we can help you get set up.
