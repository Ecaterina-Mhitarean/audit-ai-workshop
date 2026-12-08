"""Fixtures shared across the suite."""

import os
from datetime import timedelta

import pytest
from hypothesis import HealthCheck, settings

from accountsync.auth import Token
from tests.helpers import stamp

settings.register_profile("dev", max_examples=50)
settings.register_profile(
    "ci",
    max_examples=1000,
    deadline=None,  # network fakes, sleeps
    suppress_health_check=[HealthCheck.too_slow],
    derandomize=False,  # let CI find new failures
)
settings.load_profile(os.environ.get("HYPOTHESIS_PROFILE", "dev"))


@pytest.fixture
def fresh_token():
    """A token that is comfortably outside the refresh skew window."""
    return Token(access_token="tok-live", expires_at=stamp(timedelta(hours=1)))


@pytest.fixture
def stale_token():
    """A token that expired an hour ago."""
    return Token(access_token="tok-dead", expires_at=stamp(timedelta(hours=-1)))


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    """Keep a developer's own ``ACCOUNTSYNC_*`` variables out of the suite."""
    monkeypatch.delenv("ACCOUNTSYNC_TIMEOUT", raising=False)
    monkeypatch.delenv("ACCOUNTSYNC_RETRIES", raising=False)
