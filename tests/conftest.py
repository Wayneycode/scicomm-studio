"""Shared fixtures."""

from __future__ import annotations

import pytest

from scicomm_studio.mock import mock_package


@pytest.fixture
def sample_pkg():
    return mock_package("量子纠缠", model="mock", duration_sec=60)
