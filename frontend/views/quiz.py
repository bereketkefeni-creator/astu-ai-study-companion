import streamlit as st

from components.page_header import page_header
from state.session import get_client
from api.errors import ApiError


def render():
    page_header(
        "Quiz Generator",
        "Test your understanding using questions generated from your lecture materials.",
        icon="📝",
    )

    st.write("Generate practice questions based on your lecture notes.")

    topic = st.text_input(
        "Enter a topic",
        placeholder="e.g. Supervised Learning",
    )

    num_questions = st.slider(
        "Number of questions",
        min_value=1,
        max_value=10,
        value=5,
    )

    if st.button("Generate Quiz", type="primary", use_container_width=True):

        if not topic.strip():
            st.warning("Please enter a topic.")
            return

        try:
            with st.spinner("Generating your quiz..."):
                response = get_client().generate_quiz(
                    topic=topic.strip(),
                    num_questions=num_questions,
                )

            # The API returns quiz data inside the "quiz" key.
            quiz = response.get("quiz", {})

            if not quiz or not quiz.get("questions"):
                st.error("The backend returned an empty quiz.")
                return

            st.session_state["generated_quiz"] = quiz
            st.session_state["quiz_answers"] = {}
            st.session_state["quiz_submitted"] = False

        except ApiError as error:
            st.error(f"Could not generate quiz: {error}")
            return

    quiz = st.session_state.get("generated_quiz")

    if not quiz:
        st.info("Enter a topic above to generate your first quiz.")
        return

    st.divider()

    st.subheader(f"Quiz: {quiz.get('topic', topic)}")

    questions = quiz.get("questions", [])

    if not questions:
        st.warning("No questions found.")
        return

    answers = st.session_state.setdefault("quiz_answers", {})

    for index, question in enumerate(questions, start=1):

        st.markdown(f"### Question {index}")

        st.write(question["question"])

        options = question["options"]

        selected = st.radio(
            "Choose your answer:",
            options=list(options.keys()),
            format_func=lambda key: f"{key}. {options[key]}",
            key=f"quiz_answer_{index}",
            disabled=st.session_state.get("quiz_submitted", False),
        )

        answers[index] = selected

        if st.session_state.get("quiz_submitted", False):

            correct = question["correct_answer"]

            if selected == correct:
                st.success("Correct! 🎉")
            else:
                st.error(f"Incorrect. Correct answer: {correct}")

            st.info(f"Explanation: {question['explanation']}")

            st.caption(
                f"Source: {question['source']} | "
                f"Page: {question['page_number']}"
            )

        st.divider()

    if not st.session_state.get("quiz_submitted", False):

        if st.button("Submit Quiz", type="primary", use_container_width=True):

            st.session_state["quiz_submitted"] = True
            st.rerun()

    else:

        score = sum(
            1
            for index, question in enumerate(questions, start=1)
            if answers.get(index) == question["correct_answer"]
        )

        total = len(questions)

        st.subheader("Your Results")

        st.metric("Your Score", f"{score}/{total}")

        percentage = (score / total) * 100

        st.progress(percentage / 100)

        if percentage >= 80:
            st.success("Excellent work! Keep it up! 🏆")
        elif percentage >= 50:
            st.info("Good effort! Review the explanations and try again.")
        else:
            st.warning("Keep practicing. You can improve!")

        if st.button("Generate Another Quiz"):
            st.session_state.pop("generated_quiz", None)
            st.session_state.pop("quiz_answers", None)
            st.session_state.pop("quiz_submitted", None)
            st.rerun()