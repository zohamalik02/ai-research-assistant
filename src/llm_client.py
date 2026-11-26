import google.generativeai as genai
from src.config import GEMINI_API_KEY


class LLMClient:

    def __init__(self, model_name: str = "gemini-3.5-flash-lite"):
        """Initializes the Gemini API client using the active Gemini 2.5 Flash model."""
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is missing! Check your .env file.")

        genai.configure(api_key=GEMINI_API_KEY)

        try:
            self.model = genai.GenerativeModel(model_name)
        except Exception:
            # Fallback to flash-lite if needed
            self.model = genai.GenerativeModel("gemini-3.5-flash-lite")

    def get_embedding(self, text: str | list[str], task_type: str = "retrieval_document"):
        """Generates vector embedding(s) for a single text or a list of texts."""
        response = genai.embed_content(
            model="models/gemini-embedding-001",
            content=text,
            task_type=task_type
        )
        return response["embedding"]

    def generate_response(self, prompt: str) -> str:
        """Generates a basic response for general prompts."""
        response = self.model.generate_content(prompt)
        return response.text

    def answer_with_context(self, question: str, context: str) -> str:
        """Answers a user question based strictly on the provided document context."""
        rag_prompt = f"""
You are an AI Research Assistant. Answer the user's question using ONLY the provided document context below.
If the answer cannot be found in the context, clearly state: "I cannot find the answer in the provided document."

---
DOCUMENT CONTEXT:
{context}
---

USER QUESTION:
{question}
"""
        response = self.model.generate_content(rag_prompt)
        return response.text