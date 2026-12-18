import streamlit as st

from components.page_header import page_header
from state.session import get_client
from api.errors import ApiError


def render():
    page_header(
        "Study Planner",
        "Create a study plan based on your topic and available time.",
        icon="📅",
    )

    st.write("Tell the AI what you want to study and how much time you have.")

    topic = st.text_input(
        "What do you want to study?",
        placeholder="e.g. Supervised Learning",
    )

    available_hours = st.number_input(
        "Available study hours",
        min_value=0.5,
        max_value=24.0,
        value=3.0,
        step=0.5,
    )

    if st.button("Generate Study Plan", type="primary", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a study topic.")
            return

        try:
            with st.spinner("Creating your personalized study plan..."):
                result = get_client().generate_study_plan(
                    topic=topic.strip(),
                    available_hours=available_hours,
                )

            st.session_state["study_plan"] = result

        except ApiError as error:
            st.error(f"Could not generate study plan: {error}")
            return

    result = st.session_state.get("study_plan")

    if not result:
        st.info("Enter a topic to generate your first study plan.")
        return

    st.divider()
    st.subheader("Your Study Plan")

    plan = result.get("study_plan")

    if plan:
        if isinstance(plan, str):
            st.markdown(plan)
        else:
            st.write(plan)
    else:
        st.json(result)

    sources = result.get("sources", [])

    if sources:
        st.subheader("Reference Materials")

        for source in sources:
            st.info(
                f"📄 {source['source']} — Page {source['page_number']}"
            )