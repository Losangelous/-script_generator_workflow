"""AI 提供者基礎類別"""
from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """劇本生成 API 的抽象基底類別"""

    @abstractmethod
    def generate_script(self, prompt: str, system_prompt: str | None = None) -> str:
        """根據提示詞生成劇本"""
        pass
