from src.services.openai_client import OpenAIClient
from src.validators.prompt_validator import PromptValidator

class ChatService:
    def __init__(self, client: OpenAIClient):
        self.client = client

    def ask(self, prompt: str) -> str:
        PromptValidator.validate(prompt)
        result = self.client.send_prompt(prompt)
        return self._extract_message(result)

    @staticmethod
    def _extract_message(result: dict) -> str:
        try:
            content = result["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("Resposta da API em formato inesperado.") from exc

        if not content or not isinstance(content, str):
            raise ValueError("A resposta da API veio vazia ou inválida.")

        return content.strip()
