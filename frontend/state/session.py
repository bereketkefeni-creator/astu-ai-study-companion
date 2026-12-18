"""Session state and shared resources.

`st.session_state` is per browser session. Keys are declared once in `_DEFAULTS`
so every page can rely on them existing. Later milestones add their own keys here
(for example the chat history), one line each.
"""

from __future__ import annotations

import time
from typing import Optional

import streamlit as st

from api.client import StudyCompanionClient
from api.schemas import ConnectionStatus
from config import Settings, load_settings

KEY_CONNECTION = "connection_status"

_DEFAULTS: dict[str, object] = {
    KEY_CONNECTION: None,  # Optional[ConnectionStatus]
}


def init_session_state() -> None:
    """Create any missing keys without touching existing values. Safe on every rerun."""
    for key, value in _DEFAULTS.items():
        st.session_state.setdefault(key, value)


@st.cache_resource(show_spinner=False)
def _build_client(
    base_url: str, timeout: float, health_timeout: float, health_path: str
) -> StudyCompanionClient:
    return StudyCompanionClient(
        base_url, timeout=timeout, health_timeout=health_timeout, health_path=health_path
    )


def get_client(settings: Optional[Settings] = None) -> StudyCompanionClient:
    """One shared client per distinct configuration (reused across reruns)."""
    settings = settings or load_settings()
    return _build_client(
        settings.api_base_url,
        settings.request_timeout,
        settings.health_timeout,
        settings.health_path,
    )


def get_connection_status(*, force: bool = False) -> ConnectionStatus:
    """Return the cached backend status, re-checking if it is stale or `force` is set."""
    settings = load_settings()
    status: Optional[ConnectionStatus] = st.session_state.get(KEY_CONNECTION)
    is_stale = status is None or (time.time() - status.checked_at) > settings.connection_ttl
    if force or is_stale:
        status = get_client(settings).check_connection()
        st.session_state[KEY_CONNECTION] = status
    return status


def refresh_connection() -> None:
    """Button callback: force a new connection check."""
    get_connection_status(force=True)
