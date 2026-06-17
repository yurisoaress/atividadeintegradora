from src.services.chat_service import ChatService

class FakeClient:
    def send_prompt(self, prompt: str) -> dict:
        return {
            "choices": [
                {
                    "message": {
                        "content": f"Resposta simulada para: {prompt}"
                    }
                }
            ]
        }

def test_deve_receber_resposta_valida_da_api():
    service = ChatService(FakeClient())
    resposta = service.ask("Explique CI/CD")
    assert resposta == "Resposta simulada para: Explique CI/CD"
