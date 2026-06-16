"""
Simple Ollama script: extract tumour location from a radiology report.

Prerequisites:
  1. Ollama must be running (open the app on macOS/Windows, or `ollama serve` on Linux)
  2. Pull a model:  ollama pull llama3.2:1b
  3. Install the Python library:  pip install ollama
"""

import ollama

# Read a sample report
with open("radiology_reports/report_1.txt") as f:
    report = f.read()

print("=" * 60)
print("REPORT:")
print("=" * 60)
print(report)

# Ask Ollama to extract the tumour location
response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": (
                "Extract the tumour location from the following radiology report. "
                "Reply with only the tumour location, nothing else.\n\n"
                f"Report:\n{report}\n\n"
                "Tumour location:"
            ),
        }
    ],
)

print("=" * 60)
print("EXTRACTED TUMOUR LOCATION:")
print("=" * 60)
print(response["message"]["content"])
