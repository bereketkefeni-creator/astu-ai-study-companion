"""A small card for a label, a value, and optional caption / badge."""

from __future__ import annotations

import html
from typing import Optional

import streamlit as st

from components.status import badge_html


def info_card(
    label: str,
    value: str,
    caption: Optional[str] = None,
    badge: Optional[tuple[str, str]] = None,
) -> None:
    """`badge` is (label, variant) with variant in ok / warn / err / muted."""
    caption_html = f'<div class="asc-card-caption">{html.escape(caption)}</div>' if caption else ""
    badge_block = (
        f'<div class="asc-card-badge">{badge_html(*badge)}</div>' if badge else ""
    )
    st.markdown(
        '<div class="asc-card">'
        f'<div class="asc-card-label">{html.escape(label)}</div>'
        f'<div class="asc-card-value">{html.escape(value)}</div>'
        f"{caption_html}{badge_block}"
        "</div>",
        unsafe_allow_html=True,
    )
