class PromptValidator:
    @staticmethod
    def validate(prompt: str) -> None:
        if prompt is None:
            raise ValueError("O prompt não pode ser nulo.")
        if not isinstance(prompt, str):
            raise ValueError("O prompt deve ser texto.")
        if not prompt.strip():
            raise ValueError("O prompt não pode estar vazio.")
