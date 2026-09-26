from src.llm_client import LLMClient

def main():
    print("=== AI Research Assistant (Week 1 MVP) ===")
    user_input = input("\nEnter your research question: ")
    
    if not user_input.strip():
        print("Error: Question cannot be empty.")
        return

    print("\nQuerying Gemini model, please wait...\n")
    client = LLMClient()
    answer = client.ask_question(user_input)
    
    print("--- Answer ---")
    print(answer)

if __name__ == "__main__":
    main()