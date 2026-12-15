import os
from google import genai

class LLMClient:
    def __init__(self):
        api_key = os.environ.get("GEMINI_API_KEY")   # local variable
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set")
        self.model = 'gemini-3.5-flash-lite'
        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt: str) -> str:
        interaction = self.client.interactions.create(
            model = self.model,
            input = prompt
        )
        return interaction.output_text
