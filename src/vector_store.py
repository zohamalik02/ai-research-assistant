import os
import time
import chromadb
from src.llm_client import LLMClient
from src.chunker import chunk_text
from src.document_loader import load_document

llm = LLMClient()

db_path = os.path.join(os.path.dirname(__file__), "..", "chroma_db")
chroma_client = chromadb.PersistentClient(path=db_path)
collection = chroma_client.get_or_create_collection(name="research_papers")

def add_document_to_vector_store(file_path: str):
    """Loads, chunks, and embeds a document in rate-limit-safe batches."""
    text = load_document(file_path)
    chunks = chunk_text(text, chunk_size=500, overlap=50)
    
    if not chunks:
        print("No text found to add.")
        return

    print(f"Indexing {len(chunks)} chunks safely (Free Tier limit: 5/min)...")

    batch_size = 4
    for i in range(0, len(chunks), batch_size):
        batch_chunks = chunks[i : i + batch_size]
        batch_ids = [f"chunk_{j}" for j in range(i, i + len(batch_chunks))]

        print(f"Embedding chunks {i + 1} to {i + len(batch_chunks)}...")
        batch_embeddings = llm.get_embedding(batch_chunks, task_type="retrieval_document")

        collection.add(
            documents=batch_chunks,
            embeddings=batch_embeddings,
            ids=batch_ids
        )

        # Wait 62 seconds before the next batch so we never hit the 5/min quota
        if i + batch_size < len(chunks):
            print("Waiting 62 seconds for Free Tier quota reset...")
            time.sleep(62)

    print("Successfully stored all chunks and embeddings in ChromaDB!")

def search_vector_store(query: str, n_results: int = 3) -> list[str]:
    """Searches ChromaDB for the top N chunks most relevant to the query."""
    query_vector = llm.get_embedding(query, task_type="retrieval_query")

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=n_results
    )

    matched_chunks = results["documents"][0] if results["documents"] else []
    return matched_chunks