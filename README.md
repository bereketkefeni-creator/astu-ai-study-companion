# 🎓 ASTU AI Study Companion

An AI-powered study assistant that helps university students understand
lecture materials, generate quizzes, and create personalized study plans.

Built using Python, FastAPI, Streamlit, FAISS, Sentence Transformers,
and Google's Gemini API.

## Features

### 1. AI Study Assistant
- Ask questions about lecture materials.
- Retrieve relevant information using semantic search.
- Generate answers grounded in retrieved lecture content.
- Display source documents and page references.

### 2. Quiz Generator
- Generate multiple-choice questions.
- Provide four answer options.
- Display correct answers and explanations.
- Include source references.

### 3. Study Planner
- Generate study plans based on a topic.
- Consider the student's available study hours.
- Use retrieved lecture materials as context.

### 4. Exam Preparation
- Coordinate study planning and quiz generation.
- Retrieve relevant lecture materials.
- Combine multiple study tools through the Study Agent.

### 5. Document Library
- Display information about the indexed lecture document.
- Show document processing statistics.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend API | FastAPI |
| Frontend | Streamlit |
| Large Language Model | Google Gemini |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| PDF Processing | PyMuPDF |
| Data Validation | Pydantic |
| Testing | Pytest |

## Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Ingestion

1. Extract text from lecture PDFs using PyMuPDF.
2. Divide extracted text into smaller chunks.
3. Preserve document names and page numbers.
4. Generate vector embeddings using Sentence Transformers.
5. Store normalized embeddings in a FAISS index.

### Question Answering

1. A student submits a question through Streamlit.
2. The frontend sends the request to FastAPI.
3. The retriever converts the question into an embedding.
4. FAISS searches for the most relevant lecture chunks.
5. Retrieved context is passed to Gemini.
6. Gemini generates an answer grounded in the retrieved materials.
7. The frontend displays the answer and source references.

## Project Structure

```text
astu-ai-study-companion/
│
├── app/
│   ├── agent/
│   ├── api/
│   ├── generation/
│   ├── ingestion/
│   ├── retrieval/
│   ├── tools/
│   └── main.py
│
├── frontend/
│   ├── api/
│   ├── components/
│   ├── state/
│   ├── styles/
│   ├── views/
│   └── app.py
│
├── data/
│   └── uploads/
│
├── docs/
├── tests/
├── requirements.txt
├── .env.example
└── README.md
