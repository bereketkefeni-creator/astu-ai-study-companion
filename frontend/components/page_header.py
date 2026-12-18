"""Consistent title block at the top of every page."""

from __future__ import annotations

import html
from typing import Optional

import streamlit as st


def page_header(title: str, subtitle: Optional[str] = None, icon: Optional[str] = None) -> None:
    heading = f"{icon} {title}" if icon else title
    subtitle_html = f"<p>{html.escape(subtitle)}</p>" if subtitle else ""
    st.markdown(
        f'<div class="asc-page-header"><h1>{html.escape(heading)}</h1>{subtitle_html}</div>',
        unsafe_allow_html=True,
    )
