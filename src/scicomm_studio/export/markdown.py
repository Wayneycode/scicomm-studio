"""Markdown export for the three deliverables."""

from __future__ import annotations

from pathlib import Path

from scicomm_studio.models import StudioPackage


def render_markdown(pkg: StudioPackage) -> str:
    lines: list[str] = []
    lines.append(f"# 科普工坊｜{pkg.topic}")
    lines.append("")
    lines.append(f"> 模型：`{pkg.model}` · 由 scicomm-studio 本地生成")
    lines.append("")

    b = pkg.brief
    if b.one_sentence_takeaway or b.angles:
        lines.append("## 1. 编辑简报")
        lines.append("")
        lines.append(f"**选题**：{b.topic}")
        lines.append(f"**主受众**：{b.primary_audience}")
        if b.secondary_audiences:
            lines.append(f"**次受众**：{'；'.join(b.secondary_audiences)}")
        lines.append(f"**一句话主旨**：{b.one_sentence_takeaway}")
        lines.append(f"**语气**：{b.tone_and_register}")
        lines.append("")
        if b.angles:
            lines.append("### 选题角度")
            for i, a in enumerate(b.angles, 1):
                lines.append(f"{i}. **{a.title}**（{a.difficulty}）— {a.rationale}")
            lines.append("")
        if b.claims_to_fact_check:
            lines.append("### 需事实核对的表述")
            for c in b.claims_to_fact_check:
                lines.append(
                    f"- {c.claim}  \n  _为何核对_：{c.why_check}  \n  "
                    f"_建议资料_：{c.suggested_source_type}"
                )
            lines.append("")
        if b.risks_and_sensitivities:
            lines.append("### 风险与敏感点")
            for r in b.risks_and_sensitivities:
                lines.append(f"- {r}")
            lines.append("")
        if b.related_policy_or_curriculum_hooks:
            lines.append("### 主题出版 / 课程挂钩")
            for h in b.related_policy_or_curriculum_hooks:
                lines.append(f"- {h}")
            lines.append("")

    bl = pkg.book_list
    if bl.books:
        lines.append("## 2. 附注释科普书单")
        lines.append("")
        if bl.curation_note:
            lines.append(bl.curation_note)
            lines.append("")
        for i, book in enumerate(bl.books, 1):
            lines.append(f"### {i}. {book.title}")
            lines.append(f"- **作者**：{book.author}")
            lines.append(f"- **语言**：{book.language}")
            lines.append(f"- **阅读层级**：{book.reading_level}")
            lines.append(f"- **入选理由**：{book.why_it_fits}")
            if book.suggested_edition_notes:
                lines.append(f"- **版本提示**：{book.suggested_edition_notes}")
            if book.key_chapters_or_pages:
                lines.append(f"- **章节提示**：{book.key_chapters_or_pages}")
            if book.availability_hint:
                lines.append(f"- **馆藏/在版**：{book.availability_hint}")
            lines.append("")

    v = pkg.video
    if v.hook or v.shot_list:
        lines.append("## 3. 短视频拍摄包")
        lines.append("")
        lines.append(f"**平台**：{v.platform_hint}")
        lines.append(f"**目标时长**：约 {v.target_duration_sec} 秒")
        lines.append(f"**钩子**：{v.hook}")
        lines.append("")
        lines.append("### 口播稿")
        lines.append("")
        lines.append(v.spoken_script)
        lines.append("")
        if v.on_screen_text_beats:
            lines.append("### 花字要点")
            for t in v.on_screen_text_beats:
                lines.append(f"- {t}")
            lines.append("")
        if v.shot_list:
            lines.append("### 分镜表")
            lines.append("")
            lines.append("| # | 时长(s) | 画面 | 口播 | 花字 | 备注 |")
            lines.append("|---|---------|------|------|------|------|")
            for s in v.shot_list:
                lines.append(
                    f"| {s.order} | {s.duration_sec} | {_cell(s.visual)} | "
                    f"{_cell(s.spoken_line)} | {_cell(s.on_screen_text)} | {_cell(s.note)} |"
                )
            lines.append("")
        lines.append(f"**CTA**：{v.cta}")
        if v.disclaimers:
            lines.append("")
            lines.append("### 谨慎提示")
            for d in v.disclaimers:
                lines.append(f"- {d}")
            lines.append("")

    lines.append("---")
    lines.append("_生成后请人工核对事实、书目版本与口播合规。_")
    lines.append("")
    return "\n".join(lines)


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def write_markdown(pkg: StudioPackage, path: Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_markdown(pkg), encoding="utf-8")
    return path
