import pytest

from config import ConfigError, load_settings

ENV_VARS = [
    "ASTU_API_BASE_URL",
    "ASTU_HEALTH_PATH",
    "ASTU_API_TIMEOUT",
    "ASTU_HEALTH_TIMEOUT",
    "ASTU_CONNECTION_TTL",
]


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    for name in ENV_VARS:
        monkeypatch.delenv(name, raising=False)


def test_defaults():
    settings = load_settings()
    assert settings.api_base_url == "http://localhost:8000"
    assert settings.health_path == "/health"
    assert settings.request_timeout == 60.0
    assert settings.health_timeout == 3.0
    assert settings.connection_ttl == 15.0


def test_base_url_trailing_slash_is_removed(monkeypatch):
    monkeypatch.setenv("ASTU_API_BASE_URL", "http://example.com:9000/")
    assert load_settings().api_base_url == "http://example.com:9000"


def test_health_path_gets_leading_slash(monkeypatch):
    monkeypatch.setenv("ASTU_HEALTH_PATH", "api/health")
    assert load_settings().health_path == "/api/health"


@pytest.mark.parametrize("bad_url", ["localhost:8000", "ftp://x.com", "", "not a url"])
def test_invalid_base_url_raises(monkeypatch, bad_url):
    monkeypatch.setenv("ASTU_API_BASE_URL", bad_url)
    with pytest.raises(ConfigError):
        load_settings()


@pytest.mark.parametrize("value", ["abc", "0", "-5"])
def test_invalid_timeout_raises(monkeypatch, value):
    monkeypatch.setenv("ASTU_API_TIMEOUT", value)
    with pytest.raises(ConfigError):
        load_settings()
