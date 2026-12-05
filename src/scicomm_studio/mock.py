"""Deterministic offline fixtures for tests and --mock runs."""

from __future__ import annotations

from typing import Any

from scicomm_studio.models import (
    Angle,
    AnnotatedBookList,
    BookEntry,
    ClaimToCheck,
    EditorialBrief,
    Shot,
    ShortVideoPackage,
    StudioPackage,
)


def mock_brief(topic: str) -> EditorialBrief:
    return EditorialBrief(
        topic=topic,
        primary_audience="对基础科学感兴趣的大学生与城市大众读者",
        secondary_audiences=["中学科学教师", "科普图书编辑"],
        one_sentence_takeaway=f"用可核对的事实与日常类比，讲清「{topic}」到底在说什么、不在说什么。",
        angles=[
            Angle(
                title="先破常见误解",
                rationale="短视频与社媒上误解传播快，纠正误解比堆概念更有传播力。",
                difficulty="入门",
            ),
            Angle(
                title="一个可动手的思想实验",
                rationale="降低抽象感，方便镜头呈现与课堂复述。",
                difficulty="进阶",
            ),
            Angle(
                title="与当代技术/观测的接点",
                rationale="把基础概念接到可感知的应用或实验装置，服务主题出版选题。",
                difficulty="进阶",
            ),
        ],
        claims_to_fact_check=[
            ClaimToCheck(
                claim=f"关于「{topic}」的通俗比喻是否在专业上站得住",
                why_check="比喻过度简化会误导后续书单与口播",
                suggested_source_type="大学教材相应章节 + 权威科普综述",
            ),
            ClaimToCheck(
                claim="是否存在已被证伪但仍在流传的说法",
                why_check="避免二次传播伪科学",
                suggested_source_type="学科会公告 / 教科书勘误 / 同行评议综述",
            ),
        ],
        risks_and_sensitivities=[
            "避免把前沿推测写成已确立事实",
            "涉及健康/环境引申时不做个体建议",
        ],
        tone_and_register="冷静、口语、可引用；少感叹号，多限定词",
        related_policy_or_curriculum_hooks=[
            "全民科学素质行动相关主题日",
            "高校通识课/科学传播公选课素材",
        ],
    )


def mock_books(topic: str) -> AnnotatedBookList:
    return AnnotatedBookList(
        topic=topic,
        curation_note=(
            f"围绕「{topic}」按阅读门槛递进编排：先建立直觉，再补形式化与历史语境。"
            "版本信息请以馆藏与出版社官网为准。"
        ),
        books=[
            BookEntry(
                title="时间简史（插图版）",
                author="史蒂芬·霍金",
                language="中文",
                why_it_fits="大众入口书，适合引出时空与量子相关误解的对照阅读。",
                reading_level="大众",
                suggested_edition_notes="优先近年插图修订版；请核对译者与出版社。",
                key_chapters_or_pages="量子相关章节可跳读对照本选题",
                availability_hint="多数公共图书馆有馆藏",
            ),
            BookEntry(
                title="上帝掷骰子吗：量子物理史话",
                author="曹天元",
                language="中文",
                why_it_fits="中文原创量子史话，叙事强，适合短视频脚本取材与人物线。",
                reading_level="大众",
                suggested_edition_notes="请核对最新增订版次。",
                key_chapters_or_pages="纠缠与 EPR 相关章节",
            ),
            BookEntry(
                title="QED: The Strange Theory of Light and Matter",
                author="Richard P. Feynman",
                language="英文",
                why_it_fits="用路径积分直觉解释光与物质，适合进阶读者对照中文科普。",
                reading_level="大学生",
                suggested_edition_notes="有中译本《QED：光和物质的奇妙理论》，请核对译本。",
            ),
            BookEntry(
                title="量子力学概论",
                author="David J. Griffiths / Darrell F. Schroeter",
                language="中文",
                why_it_fits="标准本科教材，供编辑核对术语与可说清的边界。",
                reading_level="专业读者",
                suggested_edition_notes="中译本科教材常见；以教学用最新版为准。",
                key_chapters_or_pages="自旋、纠缠导论章节",
            ),
            BookEntry(
                title="给孩子讲量子纠缠",
                author="（示例外链书名，实作请换成真实少儿科普书目）",
                language="中文",
                why_it_fits="示范青少年层级书目如何写入书单；正式发布前请替换为已核实书目。",
                reading_level="青少年",
                suggested_edition_notes="【样例占位】mock 模式示意；实作请用 Grok 生成后人工核对。",
                availability_hint="样例条目，勿直接下单",
            ),
        ],
    )


def mock_video(topic: str, duration_sec: int = 60) -> ShortVideoPackage:
    shots = [
        Shot(
            order=1,
            visual="特写：两只手套分别装进两个信封",
            spoken_line=f"一说「{topic}」，别先想魔法。",
            on_screen_text="不是隔空传功",
            duration_sec=5,
        ),
        Shot(
            order=2,
            visual="动画：两个粒子分开飞向两侧",
            spoken_line="更像一对事先约定好的骰子，你一揭开，另一边的结果就被限制住了。",
            on_screen_text="关联，不是遥控",
            duration_sec=10,
        ),
        Shot(
            order=3,
            visual="白板板书：误解 vs 共识 两列",
            spoken_line="常见误解是：我在这边一操作，那边立刻被我控制。科学共识要窄得多。",
            on_screen_text="误解｜共识",
            duration_sec=12,
        ),
        Shot(
            order=4,
            visual="资料镜头：实验室光路或示意装置",
            spoken_line="实验验证的是统计关联，不是科幻里的瞬时通话。",
            on_screen_text="看的是统计",
            duration_sec=12,
            note="可用公版实验室素材",
        ),
        Shot(
            order=5,
            visual="出字：三本延伸阅读书脊",
            spoken_line="想往下读，我把书单放评论区，下期拆一个真正容易说错的点。",
            on_screen_text="书单在评论区",
            duration_sec=11,
        ),
        Shot(
            order=6,
            visual="结尾定格 LOGO/头像",
            spoken_line="关注，我们下期见。",
            on_screen_text="关注＋书单",
            duration_sec=5,
        ),
    ]
    spoken = "\n".join(s.spoken_line for s in shots)
    return ShortVideoPackage(
        topic=topic,
        platform_hint="短视频通用（抖音/视频号/B站竖版）",
        hook=f"「{topic}」不是隔空传功——十秒讲清它到底在说什么。",
        spoken_script=spoken,
        target_duration_sec=duration_sec,
        on_screen_text_beats=["不是隔空传功", "关联≠遥控", "看统计", "书单在评论区"],
        shot_list=shots,
        cta="关注，评论区领书单",
        disclaimers=[
            "本片为科普示意，细节以教材与综述为准",
            "不构成任何技术或医疗建议",
        ],
    )


def mock_package(topic: str, *, model: str = "mock", duration_sec: int = 60) -> StudioPackage:
    return StudioPackage(
        topic=topic,
        model=model,
        brief=mock_brief(topic),
        book_list=mock_books(topic),
        video=mock_video(topic, duration_sec=duration_sec),
    )


def mock_json_for_prompt_kind(kind: str, topic: str, duration_sec: int = 60) -> dict[str, Any]:
    if kind == "brief":
        return mock_brief(topic).model_dump()
    if kind == "books":
        return mock_books(topic).model_dump()
    if kind == "video":
        return mock_video(topic, duration_sec=duration_sec).model_dump()
    raise ValueError(f"unknown kind: {kind}")
