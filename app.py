#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""剧本生成工作流 - 图形介面"""
import io
import os
import sys

# 修复 Windows 下输出中文的编码问题
if hasattr(sys.stdout, "buffer") and getattr(sys.stdout, "encoding", "") != "utf-8":
    try:
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

import streamlit as st

from providers.gemini_provider import GeminiProvider
from providers.openai_provider import OpenAIProvider
from history_utils import (
    list_history,
    load_from_history,
    save_to_history,
    collect_session_data,
    build_conversation_doc,
)
from i18n import get_text, supported_languages

st.set_page_config(
    page_title="Script Generator",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': None,
        'Report a bug': None,
        'About': "### Script Generator\n**Author:** YohanLin96\n**GitHub:** https://github.com/Losangelous\n\nCopyright © 2024 YohanLin96"
    }
)

# Hide deploy button and customize hamburger menu
st.markdown("""
<style>
    .stTextArea textarea { font-size: 16px !important; min-height: 120px !important; }
    .stDownloadButton button { width: 100%; }
    h1 { color: #ff6b6b !important; font-weight: 700 !important; }
    /* Hide deploy button and hamburger menu */
    .st-emotion-cache-1wbqy5l, .st-emotion-cache-1pafv1e { display: none !important; }
    .stAppDeployButton, [data-testid="stAppDeployButton"] { display: none !important; }
    [data-testid="stMainMenu"] { display: none !important; }
    .st-emotion-cache-1uf6hhq { display: none !important; }
</style>
""", unsafe_allow_html=True)

# Custom settings button in top right
lang = st.session_state.get("lang", "zh")
col_title, col_settings = st.columns([0.85, 0.15])
with col_title:
    st.title("🎬 " + get_text("title", lang))
with col_settings:
    st.write("")
    st.write("")
    settings_clicked = st.button("⚙️ " + get_text("settings", lang), key="settings_btn", use_container_width=True)

# Settings expander in main area (shown when button clicked or default)
if settings_clicked:
    st.session_state.show_settings = not st.session_state.get("show_settings", False)

if st.session_state.get("show_settings", False):
    with st.container():
        st.markdown("---")
        st.subheader("🌐 " + get_text("settings", lang))
        
        # Language selection
        new_lang = st.selectbox(
            get_text("language", lang),
            ["zh", "en"],
            format_func=lambda x: get_text("chinese" if x == "zh" else "english", lang),
            index=0 if lang == "zh" else 1,
        )
        if new_lang != lang:
            st.session_state.lang = new_lang
            st.rerun()
        
        st.markdown("---")
        
        # About section
        st.markdown(f"**{get_text('author', lang)}:** YohanLin96")
        st.markdown("**GitHub:** https://github.com/Losangelous")
        st.markdown("© 2024 YohanLin96")
        
        st.markdown("---")


def get_provider(provider_name: str, api_key: str | None, model: str, base_url: str | None = None):
    provider_name = provider_name.lower()
    key = api_key or os.getenv("GEMINI_API_KEY" if provider_name == "gemini" else "OPENAI_API_KEY")
    model = model or (os.getenv("GEMINI_MODEL", "gemini-2.5-flash") if provider_name == "gemini" else os.getenv("OPENAI_MODEL", "gpt-4o-mini"))
    if provider_name == "gemini":
        return GeminiProvider(api_key=key, model=model)
    if provider_name == "gpt":
        return OpenAIProvider(api_key=key, model=model, base_url=base_url or os.getenv("OPENAI_BASE_URL"))
    raise ValueError("不支持的提供者")


# 侧边栏
with st.sidebar:
    # Get current language from session state or default to zh
    lang = st.session_state.get("lang", "zh")
    
    st.markdown("### ⚙️ " + get_text("title", lang))
    st.markdown("---")

    provider = st.radio(
        get_text("provider", lang),
        ["gemini", "gpt"],
        format_func=lambda x: get_text("gemini" if x == "gemini" else "gpt", lang),
        horizontal=False,
    )

    # AI Role selection
    role = st.selectbox(
        get_text("role", lang),
        ["shot_designer", "hollywood_screenwriter", "short_drama_writer"],
        format_func=lambda x: get_text(x, lang),
        index=0,
    )
    st.session_state.role = role

    gemini_key = None
    openai_key = None
    base_url = None

    if provider == "gemini":
        gemini_key = st.text_input(
            get_text("gemini_key_label", lang),
            value=os.getenv("GEMINI_API_KEY", ""),
            type="password",
            placeholder=get_text("gemini_key_placeholder", lang),
            help=get_text("gemini_key_help", lang),
        )
        api_key = gemini_key
        model = st.selectbox(
            get_text("model", lang),
            ["gemini-2.5-flash", "gemini-2.0-flash", "gemini-2.0-flash-lite", "gemini-1.5-pro", "gemini-1.5-flash"],
            index=0,
        )
    else:
        openai_key = st.text_input(
            get_text("openai_key_label", lang),
            value=os.getenv("OPENAI_API_KEY", ""),
            type="password",
            placeholder=get_text("openai_key_placeholder", lang),
            help=get_text("openai_key_help", lang),
        )
        api_key = openai_key
        model = st.selectbox(
            get_text("model", lang),
            ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"],
            index=0,
        )
        base_url = st.text_input(
            get_text("base_url_label", lang),
            value=os.getenv("OPENAI_BASE_URL", ""),
            placeholder=get_text("base_url_placeholder", lang),
        ) or None

    st.markdown("---")
    st.session_state.api_key = api_key
    st.session_state.provider = provider
    st.session_state.model = model
    st.session_state.base_url = base_url if provider == "gpt" else None

    # History
    st.markdown("### " + get_text("history", lang))
    records = list_history()
    if records:
        for r in records[:10]:
            created = r["created_at"][:19].replace("T", " ") if r.get("created_at") else ""
            if st.button(f"📄 {created} {r.get('preview', '')[:30]}", key=f"hist_{r['id']}", use_container_width=True):
                data = load_from_history(r["id"])
                if data and "session" in data:
                    sess = data["session"]
                    load_keys = ["mode", "project_input", "prompt_input", "intent_data", "intent_answers", "scheme_choice",
                                 "generated_script", "storyboard_content", "character_prompts",
                                 "followup_content", "followup_type", "project_phase"]
                    for k in load_keys:
                        if k in sess:
                            st.session_state[k] = sess[k]
                    for k, v in sess.items():
                        if k.startswith("confirm_"):
                            st.session_state[k] = v
                    st.rerun()
    else:
        st.caption(get_text("no_history", lang))
    st.markdown("---")
    st.caption(get_text("save_to_env", lang))

# Main content area
mode = st.radio(
    get_text("api_key", lang),
    ["quick", "project"],
    format_func=lambda x: get_text("quick_mode" if x == "quick" else "project_mode", lang),
    horizontal=True,
    key="mode_radio",
)

st.markdown("---")

if mode == "project":
    from project_intent import (
        build_intent_prompt,
        build_script_prompt,
        build_storyboard_prompt,
        build_followup_prompt,
        build_character_prompts_prompt,
        get_intent_system_prompt,
        get_script_system_prompt,
        STORYBOARD_SYSTEM,
        EXECUTION_TABLE_SYSTEM,
        MARKETING_PACK_SYSTEM,
        CHARACTER_PROMPTS_SYSTEM,
        parse_intent_response,
    )
    # Get language for AI prompts
    lang = st.session_state.get("lang", "zh")

    if "intent_data" not in st.session_state:
        st.session_state.intent_data = None
    if "intent_answers" not in st.session_state:
        st.session_state.intent_answers = {}
    if "project_phase" not in st.session_state:
        st.session_state.project_phase = 1
    if "storyboard_content" not in st.session_state:
        st.session_state.storyboard_content = ""

    st.markdown("### " + get_text("project_phase1_title", lang))
    st.caption(get_text("project_phase1_caption", lang))

    project_input = st.text_area(
        get_text("project_input_label", lang),
        placeholder="例如：創作鐵扇公主前傳動畫劇本，90分鐘院線動畫電影，合家歡..." if lang == "zh" else "E.g., Create an animated prequel script for Princess Iron Fan, 90-minute animated feature film, family-friendly...",
        height=100,
        key="project_input",
    )

    col_a, col_b = st.columns(2)
    with col_a:
        gen_questions_btn = st.button(get_text("gen_questions_btn", lang), type="primary", key="gen_questions")
    with col_b:
        if st.button(get_text("restart_btn", lang), key="reset_intent"):
            for k in ["intent_data", "intent_answers", "generated_script", "project_phase", "storyboard_content", "character_prompts", "followup_content", "followup_type"]:
                if k in st.session_state:
                    del st.session_state[k]
            st.rerun()

    if gen_questions_btn and project_input.strip():
        api_key = st.session_state.get("api_key")
        prov_name = st.session_state.provider
        env_key = "GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"
        if not api_key and not os.getenv(env_key):
            st.error(get_text("error_fill_key", lang))
        else:
            with st.spinner(get_text("analyzing_project", lang)):
                try:
                    prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                    prompt = build_intent_prompt(project_input)
                    # Use language-specific system prompt
                    system_prompt = get_intent_system_prompt(lang)
                    raw = prov.generate_script(prompt, system_prompt=system_prompt)
                    data = parse_intent_response(raw)
                    st.session_state.intent_data = data
                    st.session_state.intent_answers = {}
                    st.rerun()
                except Exception as e:
                    st.error(f"{get_text('generation_failed', lang)}: {str(e)}")

    if st.session_state.intent_data:
        data = st.session_state.intent_data
        st.markdown("---")
        st.markdown("### " + get_text("project_understanding", lang))
        st.info(data.get("summary", ""))

        schemes = data.get("schemes", [])
        if schemes:
            st.markdown("### " + get_text("schemes_title", lang))
            scheme_opts = [f"{s['key']}. {s['title']} — {s['desc']}" for s in schemes]
            default_scheme = data.get("default_scheme", "")
            if default_scheme:
                scheme_opts.append(f"{get_text('default_scheme', lang)}：{default_scheme}")
            st.radio(f"**{get_text('direction_scheme', lang)}**", options=scheme_opts, key="scheme_choice")

        creative = data.get("creative_fragments", [])
        if creative:
            st.caption(get_text("creative_fragments", lang) + "：" + " | ".join(creative))

        st.markdown("### " + get_text("confirm_points_title", lang))
        st.caption(get_text("confirm_points_caption", lang))
        confirm_points = data.get("confirm_points", [])
        for i, point in enumerate(confirm_points):
            st.text_input(f"**{i+1}. {point}**", key=f"confirm_{i}", placeholder=get_text("confirm_placeholder", lang))

        st.markdown("### " + get_text("key_choices", lang))
        questions = data.get("questions", []) + data.get("extra_questions", [])
        for q in questions:
            qid = q.get("id", "q")
            opts = q.get("options", [])
            opt_list = [f"{o['key']}. {o['label']}" for o in opts]
            qtext = q.get("question", "")
            if q.get("title"):
                qtext = f"**{q['title']}** — {qtext}"
            sel = st.radio(qtext, options=opt_list, key=f"q_{qid}")
            st.session_state.intent_answers[qid] = sel

        st.markdown("---")
        st.caption(get_text("continue_to_outline", lang))
        if st.button(get_text("generate_outline_btn", lang), type="primary", key="gen_from_intent"):
            api_key = st.session_state.get("api_key")
            prov_name = st.session_state.provider
            env_key = "GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"
            if not api_key and not os.getenv(env_key):
                st.error(get_text("error_fill_key", lang))
            else:
                confirm_pts = data.get("confirm_points", [])
                confirm_vals = [st.session_state.get(f"confirm_{i}", "") for i in range(len(confirm_pts))]
                with st.spinner(get_text("generating_script", lang)):
                    try:
                        prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                        scheme_txt = st.session_state.get("scheme_choice", "")
                        prompt = build_script_prompt(
                            data.get("summary", ""),
                            st.session_state.intent_answers,
                            confirm_vals,
                            scheme_txt,
                            confirm_points=data.get("confirm_points", []),
                            duration_minutes=data.get("duration_minutes", 90),
                        )
                        # Use language-specific system prompt
                        system_prompt = get_script_system_prompt(lang)
                        script = prov.generate_script(prompt, system_prompt=system_prompt)
                        st.session_state.generated_script = script
                        st.session_state.project_phase = 2
                        st.rerun()
                    except Exception as e:
                        st.error(f"{get_text('generation_failed', lang)}: {str(e)}")

    if "generated_script" in st.session_state and mode == "project":
        outline = st.session_state.generated_script
        data = st.session_state.get("intent_data") or {}
        phase = st.session_state.get("project_phase", 2)
        # Get actual duration from intent data
        duration = data.get("duration_minutes", 90)

        st.markdown("---")
        # Dynamic title with actual duration
        if lang == "zh":
            title_text = f"📜 {duration} 分鐘故事大綱"
        else:
            title_text = f"📜 {duration}-Minute Story Outline"
        st.markdown(f"### {title_text}")
        st.text_area(get_text("generated_script", lang), value=outline, height=350, disabled=True, label_visibility="collapsed", key="outline_display")
        st.download_button(get_text("download_outline", lang), data=outline, file_name=("故事大纲.txt" if lang == "zh" else "story_outline.txt"), mime="text/plain", key="dl_outline")

        # Export & Save
        col_exp, col_save = st.columns(2)
        with col_exp:
            session_data = collect_session_data(dict(st.session_state))
            doc = build_conversation_doc(session_data)
            st.download_button(get_text("export_doc", lang), data=doc, file_name=("对话记录.txt" if lang == "zh" else "conversation.txt"), mime="text/plain", key="dl_doc")
        with col_save:
            if st.button(get_text("save_history", lang), key="save_hist"):
                session_data = collect_session_data(dict(st.session_state))
                rid = save_to_history(session_data)
                st.success(f"{get_text('saved', lang)}: {rid}")
                st.rerun()

        next_steps = data.get("next_steps", [])
        if next_steps and phase == 2:
            st.markdown("---")
            st.markdown("### " + get_text("next_steps_title", lang))
            if data.get("next_step_suggestion"):
                st.success(get_text("next_step_suggestion", lang) + " " + data["next_step_suggestion"])
            c1, c2 = st.columns(2)
            for i, ns in enumerate(next_steps[:2]):
                with (c1 if i == 0 else c2):
                    if st.button(f"**{ns['key']}. {ns['title']}**\n\n{ns['desc']}", key=f"next_{ns['key']}"):
                        api_key = st.session_state.get("api_key")
                        prov_name = st.session_state.provider
                        if api_key or os.getenv("GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"):
                            with st.spinner(get_text("generating", lang)):
                                try:
                                    prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                                    prompt = build_storyboard_prompt(outline, ns["key"])
                                    content = prov.generate_script(prompt, system_prompt=STORYBOARD_SYSTEM)
                                    st.session_state.storyboard_content = content
                                    st.session_state.project_phase = 3
                                    st.rerun()
                                except Exception as e:
                                    st.error(str(e))

        st.markdown("---")
        if st.button(get_text("gen_characters_btn", lang), key="gen_chars"):
            api_key = st.session_state.get("api_key")
            prov_name = st.session_state.provider
            if api_key or os.getenv("GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"):
                with st.spinner(get_text("generating", lang)):
                    try:
                        prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                        prompt = build_character_prompts_prompt(outline)
                        chars = prov.generate_script(prompt, system_prompt=CHARACTER_PROMPTS_SYSTEM)
                        st.session_state.character_prompts = chars
                        st.rerun()
                    except Exception as e:
                        st.error(str(e))
        if "character_prompts" in st.session_state:
            st.markdown("#### " + ("角色设计提示词（Flux 版）" if lang == "zh" else "Character Design Prompts (Flux)"))
            st.text_area(get_text("character_prompts", lang), value=st.session_state.character_prompts, height=250, disabled=True, label_visibility="collapsed")
            st.download_button(("📥 下载角色提示词" if lang == "zh" else "📥 Download Character Prompts"), data=st.session_state.character_prompts, file_name=("角色设计提示词.txt" if lang == "zh" else "character_prompts.txt"), mime="text/plain", key="dl_chars")

        if st.session_state.get("storyboard_content") and phase >= 3:
            st.markdown("---")
            st.markdown("### " + ("《后续执行方案》" if lang == "zh" else "《Follow-up Execution Plan》"))
            st.markdown("#### " + ("分镜 / 预告内容" if lang == "zh" else "Storyboard / Preview Content"))
            st.text_area(("分镜 / 预告内容" if lang == "zh" else "Storyboard / Preview"), value=st.session_state.storyboard_content, height=200, disabled=True, label_visibility="collapsed")
            follow_ups = data.get("follow_ups", [])
            for fu in follow_ups[:2]:
                if st.button(f"**{fu['key']}. {fu['title']}** — {fu['desc']}", key=f"fu_{fu['key']}"):
                    api_key = st.session_state.get("api_key")
                    prov_name = st.session_state.provider
                    if api_key or os.getenv("GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"):
                        with st.spinner(get_text("generating", lang)):
                            try:
                                prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                                sys_prompt = EXECUTION_TABLE_SYSTEM if fu["key"].upper() == "A" else MARKETING_PACK_SYSTEM
                                prompt = build_followup_prompt(outline, st.session_state.storyboard_content, fu["key"])
                                content = prov.generate_script(prompt, system_prompt=sys_prompt)
                                st.session_state.followup_content = content
                                st.session_state.followup_type = fu["title"]
                                st.rerun()
                            except Exception as e:
                                st.error(str(e))
        if "followup_content" in st.session_state:
            st.markdown(f"#### {st.session_state.get('followup_type', (get_text('followup_title', lang)))}")
            st.text_area(get_text("followup_content", lang), value=st.session_state.followup_content, height=300, disabled=True, label_visibility="collapsed")
            st.download_button(get_text("download_followup", lang), data=st.session_state.followup_content, file_name=(("执行产物.txt" if lang == "zh" else "follow_up_output.txt")), mime="text/plain", key="dl_fu")
    st.stop()

# 快速生成模式
lang = st.session_state.get("lang", "zh")
st.markdown(get_text("quick_prompt", lang))

prompt = st.text_area(
    get_text("prompt_label", lang),
    value="",
    placeholder=get_text("prompt_placeholder", lang),
    height=150,
    help=get_text("prompt_help", lang),
    key="prompt_input",
)

col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    generate_btn = st.button(get_text("generate_btn", lang), type="primary", use_container_width=True)
with col2:
    if st.button(get_text("clear_btn", lang), use_container_width=True):
        if "generated_script" in st.session_state:
            del st.session_state.generated_script
        st.rerun()

if generate_btn:
    if not prompt.strip():
        st.error(get_text("error_empty_prompt", lang))
    else:
        api_key = st.session_state.get("api_key")
        prov_name = st.session_state.provider
        env_key = "GEMINI_API_KEY" if prov_name == "gemini" else "OPENAI_API_KEY"
        if not api_key and not os.getenv(env_key):
            st.error(get_text("error_no_key", lang))
        else:
            with st.spinner(get_text("generating", lang)):
                try:
                    prov = get_provider(st.session_state.provider, api_key=api_key, model=st.session_state.model, base_url=st.session_state.get("base_url"))
                    script = prov.generate_script(prompt)
                    st.session_state.generated_script = script
                except Exception as e:
                    st.error(f"Generation failed: {str(e)}")

if "generated_script" in st.session_state:
    st.markdown("### " + get_text("generated_script", lang))
    st.markdown("---")
    st.text_area(get_text("generated_script", lang), value=st.session_state.generated_script, height=400, disabled=True, label_visibility="collapsed")
    st.markdown("")

    col_dl, col_doc, col_hist = st.columns(3)
    with col_dl:
        st.download_button(
            label=get_text("download_txt", lang),
            data=st.session_state.generated_script,
            file_name="script.txt" if lang == "en" else "剧本.txt",
            mime="text/plain",
            use_container_width=True,
        )
    with col_doc:
        session_data = collect_session_data(dict(st.session_state))
        doc = build_conversation_doc(session_data)
        st.download_button(get_text("export_doc", lang), data=doc, file_name="conversation.txt" if lang == "en" else "对话记录.txt", mime="text/plain", key="dl_conv", use_container_width=True)
    with col_hist:
        if st.button(get_text("save_history", lang), key="save_hist_quick", use_container_width=True):
            session_data = collect_session_data(dict(st.session_state))
            rid = save_to_history(session_data)
            st.success(f"{get_text('saved', lang)}: {rid}")
            st.rerun()
