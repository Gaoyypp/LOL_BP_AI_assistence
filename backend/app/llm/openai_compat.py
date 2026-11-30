import httpx

from app.core.config import settings
from app.llm.base import ChatMessage, LLMProvider


class OpenAICompatibleProvider(LLMProvider):
    def __init__(self) -> None:
        self.name = settings.LLM_MODEL or "openai_compatible"
        self._base_url = settings.LLM_BASE_URL.rstrip("/")
        self._api_key = settings.LLM_API_KEY
        self._model = settings.LLM_MODEL

    def chat(self, messages: list[ChatMessage], temperature: float = 0.7) -> str:
        url = f"{self._base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }
        body = {
            "model": self._model,
            "messages": [m.as_dict() for m in messages],
            "temperature": temperature,
        }
        try:
            with httpx.Client(timeout=settings.LLM_TIMEOUT_SECONDS) as client:
                resp = client.post(url, headers=headers, json=body)
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]["content"]
        except httpx.HTTPError as exc:
            raise RuntimeError(f"大模型调用失败: {exc}") from exc
        except (KeyError, IndexError) as exc:
            raise RuntimeError("大模型返回格式异常") from exc
