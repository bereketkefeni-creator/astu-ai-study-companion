from __future__ import annotations

import streamlit as st

from config import ConfigError, load_settings
from components.sidebar import render_sidebar
from views import dashboard, chat, quiz, planner, documents


st.set_page_config(
    page_title="ASTU AI Study Companion",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _build_pages() -> list[st.Page]:
    return [
        st.Page(
            dashboard.render,
            title="Dashboard",
            icon=":material/dashboard:",
            url_path="dashboard",
            default=True,
        ),
        st.Page(
            chat.render,
            title="AI Chat",
            icon=":material/chat:",
            url_path="chat",
        ),
        st.Page(
            quiz.render,
            title="Quiz Generator",
            icon=":material/quiz:",
            url_path="quiz",
        ),
        st.Page(
            planner.render,
            title="Study Planner",
            icon=":material/calendar_month:",
            url_path="planner",
        ),
        st.Page(
            documents.render,
            title="Document Library",
            icon=":material/library_books:",
            url_path="documents",
        ),
    ]


def main():
    try:
        settings = load_settings()
    except ConfigError as error:
        st.error(f"Configuration problem: {error}")
        st.stop()

    pages = _build_pages()

    navigation = st.navigation(pages)

    with st.sidebar:
        render_sidebar(pages, settings)

    navigation.run()


if __name__ == "__main__":
    main()