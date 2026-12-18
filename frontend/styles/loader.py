"""Injects the custom stylesheet into the Streamlit page."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

_CSS_PATH = Path(__file__).resolve().parent / "theme.css"


def read_css() -> str:
    return _CSS_PATH.read_text(encoding="utf-8")


def load_css() -> None:
    """Call once per script run (Streamlit re-renders the page on every rerun)."""
    st.markdown(f"<style>{read_css()}</style>", unsafe_allow_html=True)
