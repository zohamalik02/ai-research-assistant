# AI Research Assistant (Multi-File RAG Pipeline)

A command-line Retrieval-Augmented Generation (RAG) assistant built with Python, ChromaDB, and the Google Gemini API. It automatically ingests multiple `.txt` documents from a local `data/` directory, splits them into overlapping chunks with unique IDs and source metadata, persists vector embeddings locally, and answers user questions strictly grounded in the indexed knowledge base.

---

## Features

- **Automated Multi-File Ingestion:** Scans the `data/` folder using `pathlib` and loads all `.txt` files dynamically.
- **Metadata-Aware Chunking:** Splits documents into overlapping character chunks (`chunk_size=500`, `overlap=100`) and tags every chunk with a unique ID (`<filename>_chunk_<n>`) and metadata (`{"source": filename, "chunk_index": n}`).
- **Persistent Vector Storage:** Stores embeddings and metadata in a local `chroma_db/` directory using ChromaDB so documents are only embedded once.
- **Rate-Limit-Safe Batch Indexing:** Embeds and inserts chunks in configurable batches with built-in delays to stay within free-tier API quotas.
- **Grounded Q&A:** Retrieves the top-k most relevant chunks via semantic similarity (`gemini-embedding-001`) and generates answers strictly from retrieved context using Gemini (`gemini-3.5-flash-lite`), refusing to hallucinate unsupported facts.

---

## Project Structure

```text
ai-research-assistant/
├── data/                        # Knowledge base source files (.txt)
│   ├── research_paper.txt
│   ├── vector_databases.txt
│   └── chunking_strategies.txt
├── src/
│   ├── app.py                   # CLI entry point, indexing orchestration, and Q&A loop
│   ├── chunker.py               # Overlapping text splitter with unique ID & metadata tagging
│   ├── config.py                # Environment variable loader and API key validation
│   ├── document_loader.py       # Folder scanner for loading multi-file .txt documents
│   ├── llm_client.py            # Gemini embedding and grounded answer generation client
│   └── vector_store.py          # ChromaDB wrapper for batch indexing and similarity search
├── chroma_db/                   # Auto-generated local vector database (gitignored)
├── .env                         # Local API key configuration (gitignored)
├── .env.example                 # Template for required environment variables
└── requirements.txt             # Python dependencies