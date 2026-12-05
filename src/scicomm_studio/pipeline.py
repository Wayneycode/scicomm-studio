"""Orchestrate brief + book list + video generation."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, Literal

from scicomm_studio.client import GrokClient
from scicomm_studio.mock import mock_package
from scicomm_studio.models import (
    AnnotatedBookList,
    EditorialBrief,
    ShortVideoPackage,
    StudioPackage,
)
from scicomm_studio.prompts import (
    SYSTEM_PROMPT,
    books_user_prompt,
    brief_user_prompt,
    video_user_prompt,
)

Part = Literal["brief", "books", "video", "all"]


class StudioPipeline:
    def __init__(
        self,
        client: GrokClient | None = None,
        *,
        mock: bool = False,
        chat_fn: Callable[..., dict[str, Any]] | None = None,
    ) -> None:
        self.client = client or GrokClient()
        self.mock = mock
        self.chat_fn = chat_fn

    def _chat(self, user: str) -> dict[str, Any]:
        if self.chat_fn is not None:
            return self.chat_fn(system=SYSTEM_PROMPT, user=user)
        return self.client.chat_json(system=SYSTEM_PROMPT, user=user)

    def generate(
        self,
        topic: str,
        *,
        audience: str | None = None,
        extra: str | None = None,
        duration_sec: int = 60,
        parts: Part = "all",
    ) -> StudioPackage:
        topic = topic.strip()
        if not topic:
            raise ValueError("topic must not be empty")

        if self.mock:
            pkg = mock_package(topic, model="mock", duration_sec=duration_sec)
            return _filter_parts(pkg, parts)

        model_name = self.client.model
        brief: EditorialBrief
        books: AnnotatedBookList
        video: ShortVideoPackage

        if parts in ("all", "brief"):
            brief = EditorialBrief.model_validate(
                self._chat(brief_user_prompt(topic, audience, extra))
            )
        else:
            brief = EditorialBrief(
                topic=topic,
                primary_audience=audience or "",
                one_sentence_takeaway="",
                angles=[],
                claims_to_fact_check=[],
                risks_and_sensitivities=[],
                tone_and_register="",
            )

        if parts in ("all", "books"):
            books = AnnotatedBookList.model_validate(
                self._chat(books_user_prompt(topic, audience, extra))
            )
        else:
            books = AnnotatedBookList(topic=topic, curation_note="", books=[])

        if parts in ("all", "video"):
            video = ShortVideoPackage.model_validate(
                self._chat(
                    video_user_prompt(topic, audience, duration_sec, extra)
                )
            )
        else:
            video = ShortVideoPackage(
                topic=topic,
                hook="",
                spoken_script="",
                target_duration_sec=duration_sec,
                shot_list=[],
            )

        pkg = StudioPackage(
            topic=topic,
            model=model_name,
            brief=brief,
            book_list=books,
            video=video,
        )
        return _filter_parts(pkg, parts)


def _filter_parts(pkg: StudioPackage, parts: Part) -> StudioPackage:
    """Keep structure intact; empty unused sections when a single part was requested."""
    if parts == "all":
        return pkg
    if parts == "brief":
        return StudioPackage(
            topic=pkg.topic,
            model=pkg.model,
            brief=pkg.brief,
            book_list=AnnotatedBookList(topic=pkg.topic, curation_note="", books=[]),
            video=ShortVideoPackage(
                topic=pkg.topic, hook="", spoken_script="", shot_list=[]
            ),
        )
    if parts == "books":
        return StudioPackage(
            topic=pkg.topic,
            model=pkg.model,
            brief=EditorialBrief(
                topic=pkg.topic,
                primary_audience="",
                one_sentence_takeaway="",
                angles=[],
                claims_to_fact_check=[],
                risks_and_sensitivities=[],
                tone_and_register="",
            ),
            book_list=pkg.book_list,
            video=ShortVideoPackage(
                topic=pkg.topic, hook="", spoken_script="", shot_list=[]
            ),
        )
    if parts == "video":
        return StudioPackage(
            topic=pkg.topic,
            model=pkg.model,
            brief=EditorialBrief(
                topic=pkg.topic,
                primary_audience="",
                one_sentence_takeaway="",
                angles=[],
                claims_to_fact_check=[],
                risks_and_sensitivities=[],
                tone_and_register="",
            ),
            book_list=AnnotatedBookList(topic=pkg.topic, curation_note="", books=[]),
            video=pkg.video,
        )
    raise ValueError(f"unknown parts: {parts}")
