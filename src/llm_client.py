from google import genai
from src.config import GEMINI_API_KEY

class LLMClient:
    def __init__(self):
        # Initialize Google Gen AI client with your API key
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        # Use gemini-3.6-flash for standard text generation
        self.model_name = "gemini-3.6-flash"

    def ask_question(self, prompt: str) -> str:
        """Sends a text prompt to Gemini and returns the response."""
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            return f"Error communicating with Gemini API: {str(e)}"