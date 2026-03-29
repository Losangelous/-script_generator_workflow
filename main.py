#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
剧本生成工作流
支援 Gemini 与 GPT API，根据提示词生成剧本
"""
import argparse
import io
import os
import sys
from pathlib import Path

# 修复 Windows 下输出中文的编码问题
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from providers.gemini_provider import GeminiProvider
from providers.openai_provider import OpenAIProvider

def get_provider(provider_name: str, **kwargs):
    """根據名稱取得 AI 提供者"""
    provider_name = provider_name.lower()
    if provider_name in ("gemini", "google"):
        api_key = kwargs.get("api_key") or os.getenv("GEMINI_API_KEY")
        model = kwargs.get("model") or os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        return GeminiProvider(api_key=api_key, model=model)
    if provider_name in ("gpt", "openai"):
        api_key = kwargs.get("api_key") or os.getenv("OPENAI_API_KEY")
        model = kwargs.get("model") or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        base_url = kwargs.get("base_url") or os.getenv("OPENAI_BASE_URL")
        return OpenAIProvider(api_key=api_key, model=model, base_url=base_url)
    raise ValueError(f"不支援的提供者: {provider_name}，請使用 gemini 或 gpt")


def main():
    parser = argparse.ArgumentParser(
        description="劇本生成工作流 - 使用 Gemini 或 GPT 根據提示詞生成劇本"
    )
    parser.add_argument(
        "prompt",
        nargs="?",
        help="劇本生成提示詞（也可透過 -p 參數傳入）",
    )
    parser.add_argument(
        "-p", "--prompt",
        dest="prompt_opt",
        help="劇本生成提示詞",
    )
    parser.add_argument(
        "-r", "--provider",
        choices=["gemini", "gpt"],
        default=os.getenv("SCRIPT_PROVIDER", "gemini"),
        help="AI 提供者：gemini 或 gpt（預設: gemini）",
    )
    parser.add_argument(
        "-o", "--output",
        help="輸出檔案路徑，不指定則印到螢幕",
    )
    parser.add_argument(
        "-m", "--model",
        help="覆寫預設模型（如 gpt-4o, gemini-1.5-pro）",
    )
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="互動模式：重複輸入提示詞生成",
    )
    parser.add_argument(
        "-t", "--duration",
        type=int,
        help="劇本時長（分鐘），如 30, 60, 90",
    )

    args = parser.parse_args()
    prompt = args.prompt or args.prompt_opt

    if not prompt and not args.interactive:
        parser.error("請提供提示詞，或使用 -i 進入互動模式")
        return

    provider = get_provider(args.provider, model=args.model)

    def generate_and_output(user_prompt: str) -> str:
        if not user_prompt.strip():
            return ""
        print(f"\n正在使用 {args.provider} 生成劇本...")
        
        # 添加時間長度要求
        if args.duration:
            user_prompt = f"{user_prompt}\n\n劇本時長要求：{args.duration} 分鐘"
        
        script = provider.generate_script(user_prompt)
        if args.output:
            Path(args.output).write_text(script, encoding="utf-8")
            print(f"已儲存至: {args.output}")
        else:
            print("\n" + "=" * 60 + "\n")
            print(script)
        return script

    if args.interactive:
        print("劇本生成工作流 - 互動模式")
        print("輸入提示詞後按 Enter 生成，輸入 quit 或 exit 結束")
        if args.duration:
            print(f"預設劇本時長：{args.duration} 分鐘")
        print("")
        while True:
            try:
                user_input = input("提示詞> ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if user_input.lower() in ("quit", "exit", "q"):
                break
            if user_input:
                generate_and_output(user_input)
    else:
        generate_and_output(prompt)


if __name__ == "__main__":
    main()
