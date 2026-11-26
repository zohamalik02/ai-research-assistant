import os
from src.llm_client import LLMClient
from src.vector_store import add_document_to_vector_store, search_vector_store, collection

llm = LLMClient()

def ask_research_assistant(question: str) -> str:
    """Retrieves relevant context from ChromaDB and generates a grounded answer."""
    relevant_chunks = search_vector_store(question, n_results=3)

    if not relevant_chunks:
        return "I couldn't find any relevant information in the document."

    context = "\n\n---\n\n".join(relevant_chunks)
    return llm.answer_with_context(question=question, context=context)

if __name__ == "__main__":
    doc_path = os.path.join("data", "research_paper.txt")

    if collection.count() == 0:
        print("Database is empty. Indexing document for the first time...")
        add_document_to_vector_store(doc_path)
    else:
        print(f"Loaded existing database with {collection.count()} chunks ready!")

    print("\n--- AI Research Assistant (Week 3: Semantic Search) ---")
    print("Type 'exit' to quit.\n")

    while True:
        user_question = input("Ask a question: ").strip()
        if user_question.lower() == "exit":
            break
        if not user_question:
            continue

        answer = ask_research_assistant(user_question)
        print(f"\nAssistant:\n{answer}\n")