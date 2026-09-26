# AI Research Assistant

An agile Python application built to run research queries against Google's Gemini models using the `google-genai` SDK.

---

## 📂 Project Architecture

```text
ai-research-assistant/
├── data/              # Source documents folder
├── notebooks/         # Interactive experimentation folder
├── src/               # Core application source code
│   ├── config.py      # Environment configuration & API key validation
│   ├── llm_client.py  # Gemini API client wrapper class
│   └── app.py         # Command-Line Interface (CLI) entry point
├── tests/             # Automated test suite
├── .env.example       # Environment template
├── .gitignore         # Prevents tracking of .venv and .env
└── README.md          # Project overview