"""Structured deliverables produced by 科普工坊."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Angle(BaseModel):
    title: str = Field(description="选题角度标题")
    rationale: str = Field(description="为什么这个角度适合当前受众")
    difficulty: Literal["入门", "进阶", "专业"] = "入门"


class ClaimToCheck(BaseModel):
    claim: str
    why_check: str
    suggested_source_type: str = Field(
        description="建议核对的资料类型，如教材、综述、官方白皮书"
    )


class EditorialBrief(BaseModel):
    topic: str
    primary_audience: str
    secondary_audiences: list[str] = Field(default_factory=list)
    one_sentence_takeaway: str
    angles: list[Angle]
    claims_to_fact_check: list[ClaimToCheck]
    risks_and_sensitivities: list[str]
    tone_and_register: str
    related_policy_or_curriculum_hooks: list[str] = Field(default_factory=list)


class BookEntry(BaseModel):
    title: str
    author: str
    language: str = "中文"
    why_it_fits: str
    reading_level: Literal["青少年", "大众", "大学生", "专业读者"] = "大众"
    suggested_edition_notes: str = ""
    key_chapters_or_pages: str = ""
    availability_hint: str = Field(
        default="",
        description="如馆藏/在版提示，非实时库存",
    )


class AnnotatedBookList(BaseModel):
    topic: str
    curation_note: str
    books: list[BookEntry]


class Shot(BaseModel):
    order: int
    visual: str
    spoken_line: str
    on_screen_text: str = ""
    duration_sec: float = 3.0
    note: str = ""


class ShortVideoPackage(BaseModel):
    topic: str
    platform_hint: str = "短视频通用（抖音/视频号/B站竖版）"
    hook: str
    spoken_script: str
    target_duration_sec: int = 60
    on_screen_text_beats: list[str] = Field(default_factory=list)
    shot_list: list[Shot]
    cta: str = "关注，下期继续拆"
    disclaimers: list[str] = Field(default_factory=list)


class StudioPackage(BaseModel):
    """Full three-part deliverable for one topic."""

    topic: str
    model: str
    brief: EditorialBrief
    book_list: AnnotatedBookList
    video: ShortVideoPackage
