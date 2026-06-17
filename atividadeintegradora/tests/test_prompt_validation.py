import pytest
from src.validators.prompt_validator import PromptValidator

def test_deve_rejeitar_prompt_vazio():
    with pytest.raises(ValueError, match="vazio"):
        PromptValidator.validate("   ")
