import streamlit as st

from components.page_header import page_header
from state.session import get_client
from api.errors import ApiError


def render():
    page_header(
        "AI Study Assistant",
        "Ask questions about your lecture materials.",
        icon="💬"
    )

    st.write("Ask a question based on your uploaded lecture notes.")

    question = st.text_area(
        "Your question",
        placeholder="What is supervised learning?",
        height=120
    )

    if st.button("Ask AI", type="primary", use_container_width=True):

        if not question.strip():
            st.warning("Please enter a question.")
            return

        try:
            with st.spinner("Analyzing your lecture materials..."):
                result = get_client().ask_question(question)

            st.subheader("Answer")
            st.markdown(result["answer"])

            st.subheader("Sources")

            for source in result["sources"]:
                st.info(
                    f"📄 {source['source']} — "
                    f"Page {source['page_number']} "
                    f"(Score: {source['score']:.3f})"
                )

        except ApiError as error:
            st.error(f"Could not generate an answer: {error}")

    st.divider()
    st.caption("Answers are generated using your lecture materials.")