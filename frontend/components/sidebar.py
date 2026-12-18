"""Custom sidebar: brand, navigation links, and the backend connection status."""

from __future__ import annotations

import html
from typing import Sequence

import streamlit as st

from components.status import badge_html, connection_badge
from config import APP_NAME, Settings
from state.session import get_connection_status, refresh_connection


def render_sidebar(pages: Sequence[st.Page], settings: Settings) -> None:
    """Draw the sidebar. Call inside `with st.sidebar:` after `st.navigation(...)`."""
    st.markdown(
        '<div class="asc-brand">'
        '<div class="asc-brand-mark">A</div>'
        "<div>"
        f'<div class="asc-brand-name">{html.escape(APP_NAME)}</div>'
        '<div class="asc-brand-sub">Smart study assistant</div>'
        "</div></div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="asc-sidebar-label">Navigate</div>', unsafe_allow_html=True)
    for page in pages:
        st.page_link(page)

    st.divider()
    st.markdown('<div class="asc-sidebar-label">Backend</div>', unsafe_allow_html=True)
    status = get_connection_status()
    label, variant = connection_badge(status)
    st.markdown(badge_html(label, variant), unsafe_allow_html=True)
    st.caption(f"`{settings.api_base_url}`")  # backticks stop Streamlit auto-linking the URL
    st.button(
        "Check connection",
        key="sidebar_check_connection",
        icon=":material/refresh:",
        on_click=refresh_connection,
        use_container_width=True,
    )
