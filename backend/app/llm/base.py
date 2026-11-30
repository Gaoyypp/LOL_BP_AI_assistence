from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class ChatMessage:
    role: str  # system / user / assistant
    content: str

    def as_dict(self) -> dict:
        return {"role": self.role, "content": self.content}


class LLMProvider(ABC):
    name: str = "base"

    @abstractmethod
    def chat(self, messages: list[ChatMessage], temperature: float = 0.7) -> str:
        """输入标准消息列表，返回模型文本。"""
