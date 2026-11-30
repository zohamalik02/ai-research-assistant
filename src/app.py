from src.chunker import chunk_documents
from src.document_loader import load_documents_from_folder
from src.llm_client import LLMClient
from src.vector_store import VectorStore


def build_context(results: dict) -> str:
    """Formats retrieved ChromaDB chunks with their source metadata for the LLM prompt."""
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    formatted_parts = []
    for doc_text, meta in zip(documents, metadatas):
        source = meta.get("source", "unknown") if meta else "unknown"
        chunk_idx = meta.get("chunk_index", "?") if meta else "?"
        formatted_parts.append(f"\n{doc_text}")

    return "\n\n---\n\n".join(formatted_parts)


def main() -> None:
    llm = LLMClient()
    store = VectorStore(persist_directory="chroma_db", collection_name="knowledge_base")

    # Index all documents only when the collection is empty
    if store.count() == 0:
        print("Indexing documents from 'data/' folder...")
        raw_docs = load_documents_from_folder("data")
        chunks = chunk_documents(raw_docs, chunk_size=500, overlap=100)
        store.add_chunks(chunks=chunks, embed_fn=llm.get_embedding)
        print(f"Indexed {store.count()} chunks across {len(raw_docs)} file(s).")
    else:
        print(f"Loaded existing vector database with {store.count()} chunks.")

    print("Type your question and press Enter (or type 'exit' to quit).\n")

    while True:
        question = input("Ask a question: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        query_embedding = llm.get_embedding(question, task_type="retrieval_query")
        results = store.query(query_embedding=query_embedding, top_k=4)
        context = build_context(results)

        if not context:
            print("No relevant context found in the knowledge base.\n")
            continue

        answer = llm.answer_with_context(question=question, context=context)
        print(f"\nAnswer:\n{answer}\n")


if __name__ == "__main__":
    main()