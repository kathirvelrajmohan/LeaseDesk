import os
from google import genai
from .llm_response import LLMResponse

class LLMClient:
    def __init__(self):
        api_key = os.environ.get("GEMINI_API_KEY")   # local variable
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set")
        self.model = os.environ.get("LLM_MODEL", "gemini-3.5-flash-lite")
        self.client = genai.Client(api_key=api_key)

    def generate(self, prompt: str, temperature: float | None = None) -> LLMResponse:
        args = {'model': self.model, 'input': prompt}
        if temperature is not None:
            args["generation_config"] = {'temperature': temperature}
        interaction = self.client.interactions.create(**args)
        return LLMResponse(
            text=interaction.output_text,
            input_tokens=interaction.usage.total_input_tokens,
            output_tokens=interaction.usage.total_output_tokens,
        )
