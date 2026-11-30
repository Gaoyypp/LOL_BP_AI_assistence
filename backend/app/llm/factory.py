from functools import lru_cache

from app.core.config import settings
from app.llm.base import LLMProvider
from app.llm.mock import MockLLMProvider
from app.llm.openai_compat import OpenAICompatibleProvider


@lru_cache
def get_provider() -> LLMProvider:
    if settings.LLM_PROVIDER == "openai_compatible":
        return OpenAICompatibleProvider()
    return MockLLMProvider()
