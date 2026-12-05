"""Model round-trip tests."""

from scicomm_studio.mock import mock_package
from scicomm_studio.models import StudioPackage


def test_mock_package_validates():
    pkg = mock_package("量子纠缠")
    assert pkg.topic == "量子纠缠"
    assert len(pkg.brief.angles) >= 3
    assert len(pkg.book_list.books) >= 5
    assert len(pkg.video.shot_list) >= 5


def test_json_roundtrip(sample_pkg):
    data = sample_pkg.model_dump()
    again = StudioPackage.model_validate(data)
    assert again.topic == sample_pkg.topic
    assert again.video.hook == sample_pkg.video.hook
