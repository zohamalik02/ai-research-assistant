import os
from dotenv import load_dotenv

load_dotenv()  # Forces Python to read your local .env file

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing! Check your .env file.")