"""多語言支援模組 (i18n)"""

I18N = {
    "zh": {
        # General
        "title": "劇本生成工作流",
        "subtitle": "支援 Gemini 與 GPT API，根據提示詞生成劇本",
        "quick_mode": "⚡ 快速生成",
        "project_mode": "🎯 專案導向（意圖鎖定 + 問卷）",
        "api_key": "API 金鑰",
        "api_key_help": "留空則使用環境變數",
        "provider": "AI 提供者",
        "gemini": "🤖 Google Gemini",
        "gpt": "✨ OpenAI GPT",
        "model": "模型",
        "language": "語言",
        "chinese": "中文",
        "english": "English",
        "settings": "設定",
        "theme": "主題",
        "dark": "深色模式",
        "light": "淺色模式",
        "system": "系統預設",
        "author": "作者",
        "history": "📁 歷史記錄",
        "no_history": "暫無歷史記錄",
        "save_to_env": "💡 建議將金鑰儲存於 .env 文件中",
        
        # Roles
        "role": "AI 角色",
        "shot_designer": "🎬 分鏡腳本設計師",
        "hollywood_screenwriter": "🎭 好萊塢編劇",
        "short_drama_writer": "📱 短劇編劇 & 創意搭檔",
        
        # API Keys
        "gemini_key_label": "Gemini API 金鑰",
        "gemini_key_placeholder": "留空則使用 .env",
        "gemini_key_help": "從 https://aistudio.google.com/app/apikey 獲取",
        "openai_key_label": "OpenAI API 金鑰",
        "openai_key_placeholder": "留空則使用 .env",
        "openai_key_help": "從 https://platform.openai.com/api-keys 獲取",
        "base_url_label": "自定義 API URL（選填）",
        "base_url_placeholder": "https://api.openai.com/v1",
        
        # Quick mode
        "quick_prompt": "輸入你的故事構想，讓 AI 為你生成完整劇本。",
        "prompt_label": "劇本提示詞",
        "prompt_placeholder": "請描述你想生成的劇本主題、風格、角色或情節...",
        "prompt_help": "越具體的描述，生成的劇本越符合你的期待",
        "generate_btn": "🚀 生成劇本",
        "clear_btn": "🗑️ 清除",
        "generating_script": "正在生成劇本，請稍候...",
        "generated_script": "📜 生成的劇本",
        "download_txt": "📥 下載劇本 (.txt)",
        "export_doc": "📄 匯出對話記錄文件",
        "save_history": "💾 儲存到歷史記錄",
        "saved": "已儲存",
        "error_empty_prompt": "請先輸入劇本提示詞！",
        "error_no_key": "請在側邊欄填入 API 金鑰，或在 .env 中設定",
        "generation_failed": "生成失敗",
        
        # Project mode - Phase 1
        "project_phase1_title": "第一階段｜項目意圖鎖定",
        "project_phase1_caption": "描述你的劇本構想，AI 將產出理解摘要與關鍵問題",
        "project_input_label": "劇本項目構想",
        "gen_questions_btn": "📋 生成項目理解與關鍵問題",
        "restart_btn": "🔄 重新開始",
        "error_fill_key": "請在側邊欄填入 API 金鑰",
        "analyzing_project": "正在分析項目並生成關鍵問題...",
        "project_understanding": "《項目理解摘要》",
        "schemes_title": "《方案與待確認重點》",
        "direction_scheme": "方向方案",
        "default_scheme": "預設",
        "creative_fragments": "📌 前期創意片段（宣傳/融資用）",
        "confirm_points_title": "《本輪待確認重點》",
        "confirm_points_caption": "選填，留空則使用模型認為最佳的預設設置",
        "confirm_placeholder": "選填，留空則採用預設最佳設置",
        "key_choices": "《關鍵選擇題》",
        "continue_to_outline": "回覆「繼續」或填寫完畢後，點擊下方按鈕進入第三階段，輸出 90 分鐘故事大綱。",
        "generate_outline_btn": "🚀 繼續並生成故事大綱",
        
        # Project mode - Phase 2/3
        "outline_title": "📜 90 分鐘故事大綱",
        "download_outline": "📥 下載大綱 (.txt)",
        "next_steps_title": "《當前最該推進的下一步》",
        "next_step_suggestion": "💡 建議",
        "gen_characters_btn": "🎨 生成角色設計提示詞（Flux 版）",
        "gen_storyboard_btn": "🎬 生成 12 格分鏡表（文字描述版）",
        "storyboard_title": "分鏡表",
        "followup_title": "後續產物",
        "download_followup": "📥 下載",
    },
    "en": {
        # General
        "title": "Script Generator Workflow",
        "subtitle": "Supports Gemini & GPT API, generate scripts from prompts",
        "quick_mode": "⚡ Quick Generate",
        "project_mode": "🎯 Project Mode (Intent Lock + Questionnaire)",
        "api_key": "API Key",
        "api_key_help": "Leave empty to use environment variable",
        "provider": "AI Provider",
        "gemini": "🤖 Google Gemini",
        "gpt": "✨ OpenAI GPT",
        "model": "Model",
        "language": "Language",
        "chinese": "中文",
        "english": "English",
        "settings": "Settings",
        "theme": "Theme",
        "dark": "Dark",
        "light": "Light",
        "system": "System Default",
        "author": "Author",
        "history": "📁 History",
        "no_history": "No history records",
        "save_to_env": "💡 Recommended to save keys in .env file",
        
        # Roles
        "role": "AI Role",
        "shot_designer": "🎬 Shot Designer",
        "hollywood_screenwriter": "🎭 Hollywood Screenwriter",
        "short_drama_writer": "📱 Short Drama Writer & Creative Partner",
        
        # API Keys
        "gemini_key_label": "Gemini API Key",
        "gemini_key_placeholder": "Leave empty to use .env",
        "gemini_key_help": "Get from https://aistudio.google.com/app/apikey",
        "openai_key_label": "OpenAI API Key",
        "openai_key_placeholder": "Leave empty to use .env",
        "openai_key_help": "Get from https://platform.openai.com/api-keys",
        "base_url_label": "Custom API URL (Optional)",
        "base_url_placeholder": "https://api.openai.com/v1",
        
        # Quick mode
        "quick_prompt": "Enter your story concept and let AI generate a complete script.",
        "prompt_label": "Script Prompt",
        "prompt_placeholder": "Describe the theme, style, characters or plot of your script...",
        "prompt_help": "More specific descriptions yield better results",
        "generate_btn": "🚀 Generate Script",
        "clear_btn": "🗑️ Clear",
        "generating_script": "Generating script, please wait...",
        "generated_script": "📜 Generated Script",
        "download_txt": "📥 Download Script (.txt)",
        "export_doc": "📄 Export Conversation Log",
        "save_history": "💾 Save to History",
        "saved": "Saved",
        "error_empty_prompt": "Please enter a script prompt first!",
        "error_no_key": "Please enter API key in sidebar, or set in .env",
        "generation_failed": "Generation failed",
        
        # Project mode - Phase 1
        "project_phase1_title": "Phase 1 | Project Intent Lock",
        "project_phase1_caption": "Describe your script concept, AI will produce understanding summary & key questions",
        "project_input_label": "Script Project Concept",
        "gen_questions_btn": "📋 Generate Project Understanding & Key Questions",
        "restart_btn": "🔄 Restart",
        "error_fill_key": "Please enter API key in sidebar",
        "analyzing_project": "Analyzing project and generating key questions...",
        "project_understanding": "《Project Understanding Summary》",
        "schemes_title": "《Schemes & Points to Confirm》",
        "direction_scheme": "Direction Scheme",
        "default_scheme": "Default",
        "creative_fragments": "📌 Creative fragments for promotion/funding",
        "confirm_points_title": "《Points to Confirm This Round》",
        "confirm_points_caption": "Optional, leave empty to use model's best default settings",
        "confirm_placeholder": "Optional, leave empty for best default",
        "key_choices": "《Key Choices》",
        "continue_to_outline": "Reply \"continue\" or after filling, click below to enter Phase 3, output 90-minute story outline.",
        "generate_outline_btn": "🚀 Continue & Generate Story Outline",
        
        # Project mode - Phase 2/3
        "outline_title": "📜 90-Minute Story Outline",
        "download_outline": "📥 Download Outline (.txt)",
        "next_steps_title": "《Next Step to Advance》",
        "next_step_suggestion": "💡 Suggestion",
        "gen_characters_btn": "🎨 Generate Character Design Prompts (Flux)",
        "gen_storyboard_btn": "🎬 Generate 12-Panel Storyboard (Text)",
        "storyboard_title": "Storyboard",
        "followup_title": "Follow-up Output",
        "download_followup": "📥 Download",
    }
}


def get_text(key: str, lang: str = "zh") -> str:
    """Get text in specified language"""
    return I18N.get(lang, I18N["zh"]).get(key, key)


def supported_languages() -> list:
    """Get list of supported languages"""
    return list(I18N.keys())
