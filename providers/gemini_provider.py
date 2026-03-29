"""Google Gemini API 提供者"""
from .base import BaseProvider

# 優先使用新版 google-genai
try:
    from google import genai
    USE_NEW_SDK = True
except ImportError:
    USE_NEW_SDK = False
    try:
        import google.generativeai as genai_legacy  # noqa: F401
    except ImportError:
        pass


# 预设剧本生成系统提示
DEFAULT_SYSTEM_PROMPT = """你是一位专业的剧本撰写者。请根据使用者的指示，生成一份完整的剧本。

剧本格式请包含：
1. 标题与简介
2. 角色介绍
3. 场景描述（标明地点、时间）
4. 对话与动作（标准剧本格式）
5. 适当的分场与转场

【字数要求】若用户指定了时长，按不少于 120 字/分钟（大纲）或 180 字/分钟（完整剧本含对话）产出；未指定时按合理篇幅详细撰写。

请使用清晰的格式，易于阅读与拍摄。"""


class GeminiProvider(BaseProvider):
    """使用 Google Gemini API 生成劇本"""

    def __init__(self, api_key: str | None = None, model: str = "gemini-2.5-flash"):
        self.api_key = api_key
        self.model = model

    def generate_script(self, prompt: str, system_prompt: str | None = None) -> str:
        sys_prompt = system_prompt or DEFAULT_SYSTEM_PROMPT
        full_prompt = f"{sys_prompt}\n\n---\n\n請根據以下要求生成劇本：\n\n{prompt}"

        if USE_NEW_SDK:
            return self._generate_new_sdk(full_prompt)
        return self._generate_legacy_sdk(full_prompt)

    def _generate_new_sdk(self, prompt: str) -> str:
        """使用 google-genai 新 SDK"""
        client = genai.Client(api_key=self.api_key) if self.api_key else genai.Client()
        response = client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return response.text or ""

    def _generate_legacy_sdk(self, prompt: str) -> str:
        """使用 google-generativeai 舊版 SDK"""
        import google.generativeai as genai_legacy
        if self.api_key:
            genai_legacy.configure(api_key=self.api_key)
        model = genai_legacy.GenerativeModel("gemini-1.5-flash" if "gemini-2" in self.model else self.model)
        response = model.generate_content(prompt)
        return response.text or ""
