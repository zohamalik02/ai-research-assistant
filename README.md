# AI Research Assistant - Document-Based Q&A (RAG)

An AI-powered research assistant built with Python and Google Gemini (`gemini-1.5-flash`). This application uses Retrieval-Augmented Generation (RAG) to answer user questions strictly based on local document content.

## Features
- **Context-Grounded Answers**: Restricts model reasoning strictly to provided source documents (`data/research_paper.txt`).
- **Anti-Hallucination Guardrails**: Explicitly states when requested information is missing from local context.
- **Interactive CLI**: Command-line loop for asking multiple context-bounded queries continuously.
- **Robust Exception Handling**: Manages file I/O errors, missing environment variables, and terminal interrupt signals cleanly.

## Project Structure
```text
ai-research-assistant/
├── data/
│   └── research_paper.txt
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── document_loader.py
│   └── llm_client.py
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
## 🛠️ Troubleshooting & Known Edge Cases

During development and testing, the following API edge cases were identified and handled:

1. **Model Endpoint Resolution (`404 Not Found`)**:
   - *Issue*: Google API version updates can cause model string deprecation errors.
   - *Solution*: Updated model initialization in `src/llm_client.py` to target active release strings (`gemini-3.8-flash`).

2. **Free Tier Rate Limits (`429 Quota Exceeded`)**:
   - *Note*: Google's Free Tier enforces a strict rate limit of 5 Requests Per Minute (RPM). If rapid queries trigger a `429` error, wait ~40 seconds for the quota window to reset before asking the next question.