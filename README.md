# SIE Workshop 2026 — From Free-Text to Structured Data: LLMs for Radiology Report Extraction

This project is part of the 2026 Summer School on Surgical, Assistive & Interventional Engineering at King's College London. Over four days, participants will build a pipeline that uses open-source large language models to extract structured tumour data (location and size) from radiology reports, without fine-tuning.

## Repository structure

### Installation guides

Step-by-step setup instructions for all required tools, covering macOS, Windows, and Linux:

- `installation-guides/00_python_installation.md` — Python (3.10+)
- `installation-guides/01_vscode_installation.md` — Visual Studio Code
- `installation-guides/02_github_installation.md` — Git and GitHub
- `installation-guides/03_label_studio_installation.md` — Label Studio (annotation tool)
- `installation-guides/04_ollama_installation.md` — Ollama (local LLM inference) (We will work with HuggingFace)

### Notebooks

- `explore_json.ipynb` — Walk-through of the Label Studio JSON export format, explaining how annotations are structured as nested dictionaries and lists
- `huggingface_intro.ipynb` — Introduction to Hugging Face: download a small language model and query it with a radiology report

### Reference material

- `prompting_and_evaluation.md` — Overview of zero-shot and few-shot prompting techniques, evaluation metrics (precision, recall, F1-score), and strict vs lenient matching

### Data

The `radiology_reports/` directory (not included in the repository) contains 100 anonymised radiology reports describing single meningioma cases prior to surgery, provided as individual `.txt` files and a combined `reports.csv` for import into Label Studio.

## Getting started

1. Follow the installation guides in order (Python, VS Code, Git, Label Studio, Ollama)
2. Create and activate the virtual environment as described in the Label Studio guide
3. Import `reports.csv` into Label Studio to begin annotating
4. Work through the notebooks to explore annotations and experiment with language models

## Additional resources

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter0/1) — A free online course covering the fundamentals of large language models
