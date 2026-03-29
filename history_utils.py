#!/usr/bin/env python3
"""历史记录与对话记录导出"""
import json
import os
from datetime import datetime
from pathlib import Path

HISTORY_DIR = Path(__file__).parent / "history"
HISTORY_DIR.mkdir(exist_ok=True)


def _safe_serialize(obj):
    """可序列化 session 数据"""
    if isinstance(obj, dict):
        return {k: _safe_serialize(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_safe_serialize(x) for x in obj]
    if isinstance(obj, (str, int, float, bool, type(None))):
        return obj
    return str(obj)


def save_to_history(session_data: dict) -> str:
    """保存当前会话到历史，返回记录 ID"""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    record_id = f"record_{ts}"
    path = HISTORY_DIR / f"{record_id}.json"
    data = {
        "id": record_id,
        "created_at": datetime.now().isoformat(),
        "session": _safe_serialize(session_data),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return record_id


def load_from_history(record_id: str) -> dict | None:
    """从历史加载会话"""
    path = HISTORY_DIR / f"{record_id}.json"
    if not path.exists():
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def list_history() -> list:
    """列出所有历史记录，按时间倒序"""
    records = []
    for f in HISTORY_DIR.glob("record_*.json"):
        try:
            with open(f, "r", encoding="utf-8") as fp:
                data = json.load(fp)
                records.append({
                    "id": data.get("id", f.stem),
                    "created_at": data.get("created_at", ""),
                    "preview": _get_preview(data.get("session", {})),
                })
        except Exception:
            pass
    records.sort(key=lambda x: x["created_at"], reverse=True)
    return records


def _get_preview(session: dict) -> str:
    """生成预览文本"""
    parts = []
    if session.get("project_input"):
        parts.append(session["project_input"][:80] + ("..." if len(session["project_input"]) > 80 else ""))
    if session.get("generated_script"):
        parts.append("[已生成大纲]")
    if session.get("intent_data", {}).get("summary"):
        parts.append("[已锁定意图]")
    return " | ".join(parts) if parts else "空记录"


def build_conversation_doc(session_data: dict) -> str:
    """将对话记录导出为完整文档"""
    lines = []
    lines.append("=" * 60)
    lines.append("剧本生成工作流 - 对话记录文档")
    lines.append(f"导出时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("=" * 60)
    lines.append("")

    # 项目构想 / 提示词
    input_text = session_data.get("project_input") or session_data.get("prompt_input")
    if input_text:
        lines.append("## 一、项目构想 / 提示词")
        lines.append("")
        lines.append(input_text)
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 项目理解摘要
    intent = session_data.get("intent_data") or {}
    if intent.get("summary"):
        lines.append("## 二、项目理解摘要")
        lines.append("")
        lines.append(intent["summary"])
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 方案选择
    if intent.get("schemes"):
        lines.append("## 三、方案与待确认重点")
        lines.append("")
        lines.append("方向方案：" + str(session_data.get("scheme_choice", "")))
        lines.append("")
        for s in intent["schemes"]:
            lines.append(f"  {s.get('key')}. {s.get('title')} — {s.get('desc')}")
        lines.append("")
        if intent.get("creative_fragments"):
            lines.append("前期创意片段：" + " | ".join(intent["creative_fragments"]))
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 问卷回答
    answers = session_data.get("intent_answers") or {}
    if answers:
        lines.append("## 四、问卷回答")
        lines.append("")
        for k, v in answers.items():
            lines.append(f"  {k}: {v}")
        lines.append("")
        confirm_pts = intent.get("confirm_points", [])
        for i, pt in enumerate(confirm_pts):
            key = f"confirm_{i}"
            val = session_data.get(key, "(未填写)")
            if isinstance(val, str):
                lines.append(f"  待确认 {i+1}. {pt}")
                lines.append(f"    回复: {val}")
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 故事大纲
    if session_data.get("generated_script"):
        lines.append("## 五、90 分钟故事大纲")
        lines.append("")
        lines.append(session_data["generated_script"])
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 分镜/预告内容
    if session_data.get("storyboard_content"):
        lines.append("## 六、分镜 / 预告片内容")
        lines.append("")
        lines.append(session_data["storyboard_content"])
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 角色设计提示词
    if session_data.get("character_prompts"):
        lines.append("## 七、角色设计提示词（Flux 版）")
        lines.append("")
        lines.append(session_data["character_prompts"])
        lines.append("")
        lines.append("-" * 40)
        lines.append("")

    # 后续执行产物
    if session_data.get("followup_content"):
        lines.append(f"## 八、{session_data.get('followup_type', '后续执行产物')}")
        lines.append("")
        lines.append(session_data["followup_content"])
        lines.append("")

    lines.append("=" * 60)
    lines.append("文档结束")
    return "\n".join(lines)


def collect_session_data(state: dict) -> dict:
    """从 session_state 收集可导出的数据（排除不可序列化项）"""
    keys = [
        "mode", "project_input", "prompt_input", "intent_data", "intent_answers", "scheme_choice",
        "generated_script", "storyboard_content", "character_prompts",
        "followup_content", "followup_type", "project_phase",
    ]
    out = {}
    for k in keys:
        if k in state and state[k] is not None:
            out[k] = state[k]
    for k, v in state.items():
        if isinstance(k, str) and k.startswith("confirm_") and k[8:].isdigit():
            out[k] = v
    return out
