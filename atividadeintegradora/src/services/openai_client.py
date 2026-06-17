import requests
from src.config import Settings

class OpenAIClient:
    def __init__(self, api_key=None, api_url=None, model=None):
        self.api_key = api_key or Settings.OPENAI_API_KEY
        self.api_url = api_url or Settings.OPENAI_API_URL
        self.model = model or Settings.OPENAI_MODEL

    def send_prompt(self, prompt: str) -> dict:
        if not self.api_key:
            raise ValueError("A variável OPENAI_API_KEY não foi configurada.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "Você é um assistente útil, objetivo e claro."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2
        }

        response = requests.post(
            self.api_url,
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
