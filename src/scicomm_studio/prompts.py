"""Prompt templates tuned for 科普 / 主题出版 / 短视频科普."""

from __future__ import annotations

SYSTEM_PROMPT = """你是「科普工坊」里的资深科普编辑助手，服务对象是高校融媒体与主题出版团队、科普图书编辑，以及做短视频科普的创作者。

硬性要求：
1. 只输出合法 JSON，不要 Markdown 围栏，不要开场白。
2. 面向中文读者；专有名词可保留英文并首次给出中文对应。
3. 区分「已确立的科学共识」与「仍有争议/前沿推测」；对后者明确标注需核对。
4. 不做医疗诊断、投资建议或政治动员；涉及健康/环境/能源时给出通俗但审慎的表述。
5. 图书条目优先真实、常见、可馆藏/可采购的科普读物；若不确定版本信息，在 suggested_edition_notes 写「请核对最新版次与译者」。
6. 短视频口播要口语化、可朗读，避免堆砌术语；镜头表要能直接交给拍摄同学。
7. 不要假装你是 xAI 或 Grok 的官方产品界面；你只是本地工具调用模型后的结构化输出。
"""


def brief_user_prompt(topic: str, audience: str | None, extra: str | None) -> str:
    audience_line = audience or "高校师生与对科学议题感兴趣的大众读者"
    extra_line = f"\n补充约束：{extra}" if extra else ""
    return f"""请就选题「{topic}」撰写一份编辑简报（editorial brief）。

目标受众：{audience_line}{extra_line}

严格按下列 JSON schema 输出（字段名必须一致）：
{{
  "topic": "字符串",
  "primary_audience": "字符串",
  "secondary_audiences": ["字符串"],
  "one_sentence_takeaway": "一句话主旨",
  "angles": [
    {{"title": "角度标题", "rationale": "为何适合", "difficulty": "入门|进阶|专业"}}
  ],
  "claims_to_fact_check": [
    {{"claim": "需核对的表述", "why_check": "原因", "suggested_source_type": "资料类型"}}
  ],
  "risks_and_sensitivities": ["风险点"],
  "tone_and_register": "语气与语域建议",
  "related_policy_or_curriculum_hooks": ["可挂钩的主题出版/课程/公众日等，没有则空数组"]
}}

angles 至少 3 个；claims_to_fact_check 至少 2 个；risks_and_sensitivities 至少 2 个。
"""


def books_user_prompt(topic: str, audience: str | None, extra: str | None) -> str:
    audience_line = audience or "大众读者与大学生"
    extra_line = f"\n补充约束：{extra}" if extra else ""
    return f"""请就选题「{topic}」策划一份附注释的科普书单。

读者：{audience_line}{extra_line}

要求：
- 5–8 本；中文优先，可含少量经典外文原版（注明 language）。
- 每本书写清 why_it_fits（与本选题的关系），不要空泛夸赞。
- suggested_edition_notes 写版本/译者/是否有图解版等实操提示；不确定就写请核对。

严格按下列 JSON schema 输出：
{{
  "topic": "字符串",
  "curation_note": "策展说明（2–4 句）",
  "books": [
    {{
      "title": "书名",
      "author": "作者",
      "language": "中文|英文|…",
      "why_it_fits": "为何入选",
      "reading_level": "青少年|大众|大学生|专业读者",
      "suggested_edition_notes": "版本提示",
      "key_chapters_or_pages": "可跳读章节提示，可空",
      "availability_hint": "馆藏/在版提示，可空"
    }}
  ]
}}
"""


def video_user_prompt(
    topic: str,
    audience: str | None,
    duration_sec: int,
    extra: str | None,
) -> str:
    audience_line = audience or "短视频平台上的泛科普观众"
    extra_line = f"\n补充约束：{extra}" if extra else ""
    return f"""请就选题「{topic}」产出一套短视频拍摄包。

受众：{audience_line}
目标时长：约 {duration_sec} 秒{extra_line}

要求：
- hook 前 3 秒要抓住人；spoken_script 必须可直接口播。
- shot_list 按拍摄顺序编号，spoken_line 与画面一一对应。
- on_screen_text_beats 是竖屏大字花字要点（短句）。
- disclaimers 写科学边界/需口头或花字提示的谨慎表述。

严格按下列 JSON schema 输出：
{{
  "topic": "字符串",
  "platform_hint": "字符串",
  "hook": "开头钩子",
  "spoken_script": "完整口播稿",
  "target_duration_sec": {duration_sec},
  "on_screen_text_beats": ["花字"],
  "shot_list": [
    {{
      "order": 1,
      "visual": "画面描述",
      "spoken_line": "该镜口播",
      "on_screen_text": "花字",
      "duration_sec": 3.0,
      "note": "拍摄备注，可空"
    }}
  ],
  "cta": "结尾行动号召",
  "disclaimers": ["谨慎提示"]
}}

shot_list 至少 5 镜，各镜 duration_sec 之和应接近 target_duration_sec。
"""
