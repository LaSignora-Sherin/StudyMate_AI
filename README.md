# StudyMate AI

**An AI-powered subject-wise document question-answering system using Retrieval-Augmented Generation (RAG).**

## Project Overview

StudyMate AI is a document-based question-answering application that allows users to upload PDF documents, organize them by subject, and ask questions based on their uploaded study materials.

The application uses semantic search to retrieve relevant document content and generates context-based answers using a Large Language Model (LLM).

## Key Features

- PDF document upload and text extraction.
- Subject-wise document organization.
- Automatic text chunking with page metadata.
- Semantic embedding generation.
- FAISS vector indexing and similarity search.
- Separate indexes for individual subjects and All Subjects.
- Context-based answer generation using Groq.
- Source document information for retrieved answers.
- Streamlit-based user interface.
- Unit testing and end-to-end pipeline testing.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Groq | LLM-based answer generation |
| Python-dotenv | Environment variable management |
| Unittest | Automated testing |

## Project Structure

```text
DevAssist/
│
├── documents/
│   ├── Computer Networks/
│   ├── Database/
│   ├── Git_GitHub/
│   ├── Machine_Learning/
│   ├── Python/
│   └── Software_Testing/
│
├── src/
│   ├── app.py
│   ├── extract_text.py
│   ├── chunk_text.py
│   ├── create_embeddings.py
│   ├── build_faiss.py
│   ├── search_faiss.py
│   ├── generate_answer.py
│   ├── subject_index.py
│   ├── subject_manager.py
│   └── subject_search.py
│
├── tests/
│   ├── test_chunking.py
│   ├── test_embeddings.py
│   ├── test_extraction.py
│   ├── test_faiss.py
│   ├── test_generation.py
│   ├── test_pipeline.py
│   ├── test_search.py
│   ├── test_subject_filtering.py
│   ├── test_subject_index.py
│   ├── test_subject_manager.py
│   └── test_subject_search.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Application Workflow

1. Upload PDF documents.
2. Extract text and page information.
3. Divide extracted text into manageable chunks.
4. Generate embeddings using Sentence Transformers.
5. Build FAISS indexes for semantic search.
6. Select a subject or All Subjects.
7. Search for relevant document chunks.
8. Pass retrieved context to the Groq API.
9. Generate an answer based on the retrieved information.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/LaSignora-Sherin/DevAssist.git
cd DevAssist
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never commit the `.env` file.

## Running the Application

From the project root, run:

```bash
streamlit run src/app.py
```

Streamlit will start the application in your browser.

## Running Tests

Run an individual test module:

```bash
python -m unittest tests.test_chunking -v
```

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

### Testing Results

**32 automated tests passed successfully.**

The test suite covers:

- PDF extraction
- Text chunking
- Embedding generation
- FAISS index creation
- Semantic search
- Answer generation
- Subject filtering
- Subject indexing
- Subject management
- Complete RAG pipeline

## Environment Configuration

The application requires a Groq API key for answer generation.

The Sentence Transformers model may download its required model files during the first execution.

## Project Status

The core document retrieval and answer-generation pipeline has been implemented and tested. The complete automated test suite currently passes all 32 tests.

---

**StudyMate AI — Making study documents easier to search and understand.**