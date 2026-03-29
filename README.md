# 剧本生成工作流

使用 **Gemini** 或 **GPT** API 根据提示词自动生成剧本。

## 功能

- 支持 Google Gemini API
- 支持 OpenAI GPT API
- 可切换使用不同 AI 提供者
- **图形介面**：网页式操作，方便使用
- **导出对话记录**：将整个创作过程导出为完整文档
- **历史记录**：保存会话、随时加载历史项目
- 指令列模式：互动模式、输出至档案

## 安装

```bash
cd script_generator_workflow
pip install -r requirements.txt
```

## 图形介面（推荐）

```bash
streamlit run app.py
```

启动后会自动开启浏览器，可用两种模式：

### ⚡ 快速生成
- 输入剧本提示词，一键生成剧本
- 支持导出对话记录、保存到历史

### 🎯 专案导向（意图锁定 + 问卷）
专案意图锁定流程：
1. **第一阶段**：描述剧本构想 → AI 产出《项目理解摘要》、方案选项、待确认重点、创意片段、关键问题
2. **回答问卷**：选择方向方案、填写待确认重点、选择 A/B/C 选项
3. **继续生成**：产出 90 分钟故事大纲
4. **导出文档**：导出完整对话记录为 .txt 文档
5. **保存历史**：将当前会话保存到历史记录
6. **下一步**：选择 A（前 50 镜头分镜）或 B（90 秒预告片清单+文案+配音稿）
7. **角色设计**：一键生成 Flux 版角色设计提示词
8. **后续执行**：分镜执行表 或 海报与宣发文案包

适用于长片、动画电影、纯 AI 制作、需精准锁定方向的商业剧本

## 历史记录与导出

- **侧边栏**：显示最近 10 条历史记录，点击可加载
- **导出对话记录文档**：生成包含项目构想、问卷回答、大纲、分镜等完整内容的 .txt 文件
- **保存到历史记录**：将当前会话保存，历史文件存放在 `history/` 目录

## 设定 API 金钥

1. 复制环境变量范例：
   ```bash
   copy .env.example .env
   ```

2. 编辑 `.env`，填入你的 API 金钥：

   **Gemini**（取得金钥：https://aistudio.google.com/app/apikey）
   ```
   GEMINI_API_KEY=你的金钥
   ```

   **GPT**（取得金钥：https://platform.openai.com/api-keys）
   ```
   OPENAI_API_KEY=你的金钥
   ```

## 使用方式

### 基本用法

```bash
# 使用 Gemini（预设）生成剧本
python main.py "一位年轻人在咖啡厅遇见初恋的故事"

# 使用 GPT 生成剧本
python main.py -r gpt "科幻短剧：机器人学会了爱"
```

### 输出到档案

```bash
python main.py -o 剧本.txt "浪漫喜剧：相亲的意外结局"
```

## 专案结构

```
script_generator_workflow/
├── app.py               # 图形介面（Streamlit）
├── main.py              # 指令列主程式
├── project_intent.py    # 专案意图锁定逻辑
├── history_utils.py     # 历史记录与导出
├── history/             # 历史记录存放目录
├── providers/
├── requirements.txt
└── .env.example
```

## 授權

Copyright (c) 2024 YohanLin96 https://github.com/Losangelous

MIT License
