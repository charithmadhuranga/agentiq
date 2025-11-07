import google.generativeai as genai
import os
from agentiq.utils.logger import log

class Gemini:
    def __init__(self, model_name: str):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable not set.")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)

    def generate_content(self, prompt: str):
        log(f"Generating content with Gemini model: {self.model.model_name}")
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            log(f"ERROR: Error generating content with Gemini: {e}")
            return f"Error: Could not generate content. {e}"
