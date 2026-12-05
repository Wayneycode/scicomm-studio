"""Client helpers without network."""

import pytest

from scicomm_studio.client import XAIError, parse_json_object


def test_parse_plain_json():
    assert parse_json_object('{"a": 1}') == {"a": 1}


def test_parse_fenced_json():
    text = """```json
{"topic": "x"}
```"""
    assert parse_json_object(text)["topic"] == "x"


def test_parse_rejects_array():
    with pytest.raises(XAIError):
        parse_json_object("[1,2]")


def test_parse_rejects_garbage():
    with pytest.raises(XAIError):
        parse_json_object("not-json")
