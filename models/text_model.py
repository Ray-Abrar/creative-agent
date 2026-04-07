from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

class Llama3TextModel:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("Missing GROQ_API_KEY in .env")
        self.client = Groq(api_key=api_key)

    def generate(self, prompt):
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content