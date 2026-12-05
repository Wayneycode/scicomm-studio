"""Excel (.xlsx) export — book list sheet is the primary editor-facing artifact."""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

from scicomm_studio.models import StudioPackage


def write_excel(pkg: StudioPackage, path: Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()

    # --- Book list (first sheet; matches how editors work in Excel) ---
    ws_books = wb.active
    ws_books.title = "科普书单"
    headers = [
        "序号",
        "书名",
        "作者",
        "语言",
        "阅读层级",
        "入选理由",
        "版本提示",
        "章节提示",
        "馆藏/在版提示",
        "选题",
    ]
    ws_books.append(headers)
    _style_header(ws_books)
    for i, book in enumerate(pkg.book_list.books, 1):
        ws_books.append(
            [
                i,
                book.title,
                book.author,
                book.language,
                book.reading_level,
                book.why_it_fits,
                book.suggested_edition_notes,
                book.key_chapters_or_pages,
                book.availability_hint,
                pkg.topic,
            ]
        )
    _autosize(ws_books, max_width=48)
    if pkg.book_list.curation_note:
        ws_books.append([])
        ws_books.append(["策展说明", pkg.book_list.curation_note])

    # --- Brief ---
    ws_brief = wb.create_sheet("编辑简报")
    b = pkg.brief
    rows = [
        ("选题", b.topic),
        ("主受众", b.primary_audience),
        ("次受众", "；".join(b.secondary_audiences)),
        ("一句话主旨", b.one_sentence_takeaway),
        ("语气与语域", b.tone_and_register),
        ("模型", pkg.model),
    ]
    ws_brief.append(["字段", "内容"])
    _style_header(ws_brief)
    for row in rows:
        ws_brief.append(list(row))
    ws_brief.append([])
    ws_brief.append(["角度", "难度", "理由"])
    for a in b.angles:
        ws_brief.append([a.title, a.difficulty, a.rationale])
    ws_brief.append([])
    ws_brief.append(["需核对表述", "原因", "建议资料类型"])
    for c in b.claims_to_fact_check:
        ws_brief.append([c.claim, c.why_check, c.suggested_source_type])
    ws_brief.append([])
    ws_brief.append(["风险与敏感点"])
    for r in b.risks_and_sensitivities:
        ws_brief.append([r])
    ws_brief.append([])
    ws_brief.append(["主题出版/课程挂钩"])
    for h in b.related_policy_or_curriculum_hooks:
        ws_brief.append([h])
    _autosize(ws_brief, max_width=56)

    # --- Video / shots ---
    ws_video = wb.create_sheet("短视频分镜")
    v = pkg.video
    ws_video.append(["字段", "内容"])
    _style_header(ws_video)
    for row in [
        ("选题", v.topic),
        ("平台", v.platform_hint),
        ("钩子", v.hook),
        ("目标时长(秒)", v.target_duration_sec),
        ("CTA", v.cta),
        ("花字要点", "｜".join(v.on_screen_text_beats)),
        ("口播稿", v.spoken_script),
        ("谨慎提示", "；".join(v.disclaimers)),
    ]:
        ws_video.append(list(row))
    ws_video.append([])
    ws_video.append(["镜号", "时长(s)", "画面", "口播", "花字", "备注"])
    for s in v.shot_list:
        ws_video.append(
            [s.order, s.duration_sec, s.visual, s.spoken_line, s.on_screen_text, s.note]
        )
    _autosize(ws_video, max_width=56)

    wb.save(path)
    return path


def _style_header(ws) -> None:
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical="top")


def _autosize(ws, max_width: int = 40) -> None:
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        length = 0
        for cell in col:
            val = "" if cell.value is None else str(cell.value)
            length = max(length, min(len(val), max_width))
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[letter].width = max(12, length + 2)
