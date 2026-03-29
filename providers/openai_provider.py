"""OpenAI GPT API 提供者（優先使用官方 SDK，失敗時用 HTTP 備援）"""
import json
import urllib.request
from .base import BaseProvider

DEFAULT_SYSTEM_PROMPT = """你是一位专业的剧本撰写者。请根据使用者的指示，生成一份完整的剧本。

剧本格式请包含：
1. 标题与简介
2. 角色介绍
3. 场景描述（标明地点、时间）
4. 对话与动作（标准剧本格式）
5. 适当的分场与转场

【字数要求】若用户指定了时长，按不少于 120 字/分钟（大纲）或 180 字/分钟（完整剧本含对话）产出；未指定时按合理篇幅详细撰写。

请使用清晰的格式，易于阅读与拍摄。"""


def _call_api_http(api_key: str, model: str, messages: list, base_url: str = "https://api.openai.com/v1") -> str:
    """使用 HTTP 直接呼叫 OpenAI API（當官方 SDK 無法使用時的備援）"""
    url = f"{base_url.rstrip('/')}/chat/completions"
    data = json.dumps({"model": model, "messages": messages}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read().decode())
    return result["choices"][0]["message"]["content"] or ""


class OpenAIProvider(BaseProvider):
    """使用 OpenAI GPT API 生成劇本"""

    def __init__(
        self,
        api_key: str | None = None,
        model: str = "gpt-4o-mini",
        base_url: str | None = None,
    ):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url or "https://api.openai.com/v1"
        self._client = None

    def _get_client(self):
        """延遲建立 OpenAI 用戶端（避免啟動時匯入失敗）"""
        if self._client is None:
            try:
                from openai import OpenAI
                self._client = OpenAI(api_key=self.api_key, base_url=self.base_url)
            except ImportError:
                self._client = False  # 標記為不可用
        return self._client if self._client else None

    def generate_script(self, prompt: str, system_prompt: str | None = None) -> str:
        sys_prompt = system_prompt or DEFAULT_SYSTEM_PROMPT
        user_content = f"請根據以下要求生成劇本：\n\n{prompt}"
        messages = [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_content},
        ]

        client = self._get_client()
        if client:
            try:
                response = client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                )
                return response.choices[0].message.content or ""
            except Exception:
                pass

        # 備援：使用 HTTP 直接呼叫
        if not self.api_key:
            raise ValueError("請提供 OPENAI_API_KEY")
        return _call_api_http(self.api_key, self.model, messages, self.base_url)
