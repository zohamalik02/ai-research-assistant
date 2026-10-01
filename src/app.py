import sys
from src.document_loader import load_document
from src.llm_client import LLMClient


def main():
    print("=========================================")
    print("   AI Research Assistant - RAG Mode     ")
    print("=========================================\n")

    doc_path = "data/research_paper.txt"

    # Step 1: Load Document
    try:
        print(f"Loading document from '{doc_path}'...")
        document_text = load_document(doc_path)
        print("Document loaded successfully!\n")
    except Exception as e:
        print(f"Error loading document: {e}")
        sys.exit(1)

    # Step 2: Initialize LLM Client
    client = LLMClient()

    # Step 3: Interactive Q&A Loop
    print("Ask any question about the document (type 'exit' or 'quit' to stop):\n")

    while True:
        try:
            user_question = input("Question: ").strip()

            if not user_question:
                continue

            if user_question.lower() in ["exit", "quit"]:
                print("Exiting AI Research Assistant. Goodbye!")
                break

            print("\nThinking...")
            answer = client.answer_with_context(user_question, document_text)
            print(f"\nAnswer:\n{answer}\n")
            print("-" * 50)

        except KeyboardInterrupt:
            print("\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}\n")


if __name__ == "__main__":
    main()