"""Pipeline with mock + injectable chat_fn."""

from scicomm_studio.mock import mock_json_for_prompt_kind
from scicomm_studio.pipeline import StudioPipeline


def test_mock_pipeline_all():
    pipe = StudioPipeline(mock=True)
    pkg = pipe.generate("黑洞信息悖论", duration_sec=45)
    assert pkg.model == "mock"
    assert pkg.brief.topic == "黑洞信息悖论"
    assert pkg.book_list.books
    assert pkg.video.shot_list


def test_mock_pipeline_books_only():
    pipe = StudioPipeline(mock=True)
    pkg = pipe.generate("光合作用", parts="books")
    assert pkg.book_list.books
    assert pkg.brief.angles == []
    assert pkg.video.shot_list == []


def test_chat_fn_injection():
    calls: list[str] = []

    def fake_chat(*, system: str, user: str):
        calls.append(user)
        if "编辑简报" in user:
            return mock_json_for_prompt_kind("brief", "测试选题")
        if "科普书单" in user:
            return mock_json_for_prompt_kind("books", "测试选题")
        if "短视频" in user:
            return mock_json_for_prompt_kind("video", "测试选题", 60)
        raise AssertionError(user)

    pipe = StudioPipeline(mock=False, chat_fn=fake_chat)
    pkg = pipe.generate("测试选题")
    assert len(calls) == 3
    assert pkg.brief.one_sentence_takeaway
    assert len(pkg.book_list.books) >= 1
