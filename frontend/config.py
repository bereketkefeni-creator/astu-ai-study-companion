"""Frontend configuration.

Everything here comes from environment variables (optionally loaded from a local
``frontend/.env`` file). The frontend never holds API keys: the Gemini key and any
other secret belong to the backend only.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

try:  # python-dotenv makes local setup easier, but it is not required at runtime.
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parent / ".env")
except ImportError:  # pragma: no cover
    pass

APP_NAME = "ASTU AI Study Companion"
APP_TAGLINE = "Your AI-powered university study assistant"
APP_ICON = "🎓"

DEFAULT_API_BASE_URL = "http://localhost:8000"
DEFAULT_HEALTH_PATH = "/health"


class ConfigError(ValueError):
    """Raised when an environment variable has an invalid value."""


@dataclass(frozen=True)
class Settings:
    api_base_url: str
    health_path: str
    request_timeout: float  # seconds, for normal API calls (LLM calls can be slow)
    health_timeout: float  # seconds, for the quick connection check
    connection_ttl: float  # seconds before the connection status is re-checked


def _float_env(name: str, default: float) -> float:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        value = float(raw)
    except ValueError as exc:
        raise ConfigError(f"{name} must be a number, got {raw!r}.") from exc
    if value <= 0:
        raise ConfigError(f"{name} must be greater than 0, got {raw!r}.")
    return value


def _base_url_env() -> str:
    raw = os.environ.get("ASTU_API_BASE_URL", DEFAULT_API_BASE_URL).strip()
    parsed = urlparse(raw)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ConfigError(
            "ASTU_API_BASE_URL must start with http:// or https:// "
            f"(for example {DEFAULT_API_BASE_URL}), got {raw!r}."
        )
    return raw.rstrip("/")


def _health_path_env() -> str:
    raw = os.environ.get("ASTU_HEALTH_PATH", DEFAULT_HEALTH_PATH).strip()
    return raw if raw.startswith("/") else f"/{raw}"


def load_settings() -> Settings:
    """Read settings from the environment. Raises ConfigError on bad values."""
    return Settings(
        api_base_url=_base_url_env(),
        health_path=_health_path_env(),
        request_timeout=_float_env("ASTU_API_TIMEOUT", 60.0),
        health_timeout=_float_env("ASTU_HEALTH_TIMEOUT", 3.0),
        connection_ttl=_float_env("ASTU_CONNECTION_TTL", 15.0),
    )
