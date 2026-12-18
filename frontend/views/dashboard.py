"""Dashboard (placeholder for Milestone 1).

It shows only facts the frontend actually knows: the backend connection state and
its configuration. There are no study statistics yet because no backend endpoint
supplies them, and nothing here is mocked.
"""

from __future__ import annotations

import streamlit as st

from components.metric_card import info_card
from components.page_header import page_header
from components.status import connection_badge, empty_state
from config import APP_TAGLINE, load_settings
from state.session import get_connection_status

# (title, description) of the tools that will be built in later milestones.
_PLANNED_TOOLS = [
    ("AI Chat", "Ask questions about your lecture materials and see the sources."),
    ("Quiz Generator", "Generate multiple-choice questions on any topic."),
    ("Study Planner", "Turn your topic and available hours into a study plan."),
    ("Document Library", "Upload and manage your PDF lecture notes."),
]


def render() -> None:
    settings = load_settings()
    status = get_connection_status()
    label, variant = connection_badge(status)

    page_header("Dashboard", APP_TAGLINE, icon="🎓")

    st.subheader("System status")
    col_backend, col_api, col_build = st.columns(3)
    with col_backend:
        info_card("Backend", "FastAPI backend", caption=status.detail, badge=(label, variant))
    with col_api:
        info_card(
            "API address",
            settings.api_base_url,
            caption=f"Connection check: GET {settings.health_path}",
        )
    with col_build:
        info_card(
            "Frontend build",
            "Foundation ready",
            caption="Navigation, sidebar and API client are in place. Study tools come next.",
        )

    st.subheader("Study tools")
    columns = st.columns(len(_PLANNED_TOOLS))
    for column, (title, description) in zip(columns, _PLANNED_TOOLS):
        with column:
            info_card(title, "Not available yet", caption=description, badge=("Not built yet", "muted"))

    st.subheader("Your activity")
    empty_state(
        "No activity to show yet",
        "Document counts and study history will appear here once the backend endpoints "
        "for them are connected.",
        icon="📊",
    )
