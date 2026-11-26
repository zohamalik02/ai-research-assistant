# AI Research Assistant (RAG Pipeline)

A Retrieval-Augmented Generation (RAG) command-line assistant built with Python, Google Gemini API, and ChromaDB. It indexes local research documents into a persistent vector database and answers user questions strictly grounded in the provided document context.

## Features

- **Document Loading & Chunking:** Loads plain-text research papers and splits them into overlapping semantic chunks (`chunker.py`) to preserve context across boundaries.
- **Vector Embeddings & Persistence:** Generates dense vector embeddings using `models/gemini-embedding-001` with rate-limit-safe batching and stores them locally in **ChromaDB** (`chroma_db/`).
- **Semantic Search:** Retrieves the top-most relevant document chunks for any user query using cosine similarity search.
- **Strict Grounding Guardrail:** Uses `gemini-3.5-flash-lite` to synthesize answers exclusively from retrieved chunks, preventing hallucinations on out-of-scope questions.

## Project Structure

```text
ai-research-assistant/
├── data/
│   └── research_paper.txt    # Source research document
├── src/
│   ├── app.py                # Main CLI entry point and Q&A loop
│   ├── chunker.py            # Overlapping text segmentation
│   ├── config.py             # Environment variable and API key loader
│   ├── document_loader.py    # Text file reader
│   ├── llm_client.py         # Gemini LLM and embedding client
│   └── vector_store.py       # ChromaDB indexing and retrieval
├── .env.example              # Template for environment variables
├── .gitignore                # Excludes .env, .venv, and local chroma_db/
└── requirements.txt          # Python dependencies

## Development Challenges & Solutions

During the development of this RAG pipeline, several technical and API-level challenges were encountered and resolved. Initially, generating embeddings one chunk at a time quickly triggered Google AI Studio's free-tier rate limit of 5 requests per minute (`429 Quota Exceeded`), which was solved by refactoring the indexing logic to process chunks in controlled batches of four with timed `time.sleep` cooldown intervals and persisting the resulting vectors locally in ChromaDB so re-indexing is never required across sessions. Additionally, heavy iterative testing exhausted the daily free-tier request cap on the primary chat model (`gemini-3.8-flash`) and exposed deprecated model endpoints (`gemini-2.5-flash`), which was resolved by migrating the generation client to `gemini-3.5-flash-lite` with an automatic fallback mechanism. Finally, early syntax and indentation issues in the Python client modules were resolved through structured code modularization and strict prompt engineering guardrails to prevent LLM hallucinations on out-of-scope queries.