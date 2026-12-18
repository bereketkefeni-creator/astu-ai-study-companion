import streamlit as st

from components.page_header import page_header


def render():
    page_header(
        "Document Library",
        "View the lecture material currently indexed by your AI Study Companion.",
        icon="📚",
    )

    st.subheader("Indexed Lecture Material")

    st.info("Your AI Study Companion currently uses the following lecture document.")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Document", "lecturenotes.pdf")

    with col2:
        st.metric("Total Pages", "86")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Processed Chunks", "493")

    with col2:
        st.metric("Embedding Dimensions", "384")

    st.divider()

    st.subheader("Document Processing")

    st.markdown(
        """
        Your lecture document goes through these stages:

        1. **PDF Extraction:** Extract text while preserving page numbers.
        2. **Text Chunking:** Divide the extracted text into smaller sections.
        3. **Embedding Generation:** Convert text chunks into numerical vectors.
        4. **Vector Indexing:** Store vectors in FAISS for similarity search.
        5. **Retrieval:** Find relevant lecture sections when you ask questions.
        """
    )

    st.caption(
        "Dynamic document uploads are not implemented yet. "
        "The current system uses a predefined lecture PDF."
    )