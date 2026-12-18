"""Loading, empty, error and status building blocks shared by every page."""

from __future__ import annotations

import html
from contextlib import contextmanager
from typing import Iterator, Optional

import streamlit as st

from api.schemas import ConnectionState, ConnectionStatus

# state -> (badge label, badge variant)
_CONNECTION_BADGES = {
    ConnectionState.CONNECTED: ("Connected", "ok"),
    ConnectionState.UNHEALTHY: ("Reachable, not healthy", "warn"),
    ConnectionState.UNREACHABLE: ("Not connected", "err"),
}


def badge_html(label: str, variant: str = "muted") -> str:
    """A small pill. `variant` is one of: ok, warn, err, muted."""
    return f'<span class="asc-badge asc-badge--{variant}">{html.escape(label)}</span>'


def connection_badge(status: ConnectionStatus) -> tuple[str, str]:
    """(label, variant) for a connection status."""
    return _CONNECTION_BADGES[status.state]


@contextmanager
def loading(message: str = "Working...") -> Iterator[None]:
    """Loading state for slow calls: `with loading("Asking the AI..."): ...`"""
    with st.spinner(message):
        yield


def empty_state(title: str, message: str, icon: str = "📭") -> None:
    st.markdown(
        '<div class="asc-empty">'
        f'<div class="asc-empty-icon">{html.escape(icon)}</div>'
        f'<div class="asc-empty-title">{html.escape(title)}</div>'
        f'<div class="asc-empty-message">{html.escape(message)}</div>'
        "</div>",
        unsafe_allow_html=True,
    )


def error_state(title: str, message: str, details: Optional[str] = None) -> None:
    """Visible error with optional technical details tucked into an expander."""
    st.error(f"**{title}**\n\n{message}", icon="🚫")
    if details:
        with st.expander("Technical details"):
            st.code(details, language=None)


def coming_soon(feature: str, description: str) -> None:
    """Honest placeholder for a page that is not built yet."""
    st.markdown(
        '<div class="asc-empty">'
        '<div class="asc-empty-icon">🚧</div>'
        f'<div class="asc-empty-title">{html.escape(feature)} is not built yet</div>'
        f'<div class="asc-empty-message">{html.escape(description)}</div>'
        f'<div style="margin-top:0.8rem">{badge_html("Not built yet", "muted")}</div>'
        "</div>",
        unsafe_allow_html=True,
    )
