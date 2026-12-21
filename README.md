# StudyMate AI – Textbook-Based College Study Assistant

## Project Description

StudyMate AI is an AI-powered study assistant that helps college students understand and answer questions using their prescribed textbooks, reference books, and study materials.

It retrieves relevant information from uploaded academic materials and generates structured answers based on the marks allocated to each question.

The application aims to preserve textbook terminology, provide document and page references, and avoid unsupported answers.

## Target Users
- College Students
- Teaching Staff
- Academic Institutions

## Subject Libraries

- Separate knowledge libraries for each subject.
- Multiple textbooks and study materials within each subject.
- Subject-specific search.
- Cross-subject search across available libraries.

## Supported Materials

Planned support:
- Text-based PDF documents.
- Scanned PDF documents using OCR.
- JPG, JPEG and PNG images.
- Question papers uploaded as PDFs or images.

## Main Features

- Subject-wise material management.
- PDF text extraction.
- OCR for scanned documents.
- Text chunking and embeddings.
- Semantic search using FAISS.
- Cross-subject retrieval.
- Typed questions and uploaded question papers.
- Multiple-question processing.
- Marks-based answer generation.
- Document, chapter and page references.
- Responses grounded in available study materials.

## Marks-Based Answer Generation

The application will support:
- 2 Marks – Concise answers.
- 3 Marks – Short explanations.
- 5 Marks – Structured answers.
- 8 Marks – Detailed explanations.
- 10 Marks – Comprehensive answers.
- Custom marks and answer depth.

## Technologies

- Python
- Streamlit
- Sentence Transformers
- FAISS
- Groq API
- PyPDF / PyMuPDF
- OCR tools (planned)
- Pillow

## Reliability Principles

- Use uploaded academic materials as the primary evidence.
- Preserve important textbook terminology.
- Include source references wherever available.
- Clearly indicate when information is not found in the available materials.
- Avoid presenting unsupported information as textbook content.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd DevAssist
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload `.env` to GitHub.

## Running the Application

```bash
streamlit run src/app.py
```

## Running Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Planned Project Structure

```text
DevAssist/
│
├── documents/
├── sample_data/
├── subject_libraries/
│   ├── data_science/
│   ├── python_programming/
│   └── dbms/
│
├── src/
│   ├── app.py
│   ├── extract_text.py
│   ├── chunk_text.py
│   ├── create_embeddings.py
│   ├── build_faiss.py
│   ├── search_faiss.py
│   ├── generate_answer.py
│   └── test_pipeline.py
│
├── tests/
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

*The subject-library structure above is planned and will be implemented during development.*

## Current Limitations

- Existing implementation primarily supports text-based PDFs.
- OCR and image understanding are not yet implemented.
- Subject-wise and cross-subject libraries are planned.
- Question-paper parsing is planned.
- Marks-based answer generation is planned.
- Answer quality depends on source quality and retrieval accuracy.
- Groq API answer generation requires an internet connection.

## How StudyMate AI Will Work

1. Create or select a subject.
2. Upload textbooks and study materials.
3. Extract text and process scanned content.
4. Divide content into searchable chunks.
5. Generate embeddings.
6. Store the vectors in subject-specific FAISS indexes.
7. Accept typed questions or uploaded question papers.
8. Retrieve relevant information from the selected subject or all subjects.
9. Generate answers according to the requested marks.
10. Display answers with available document and page references.

## Future Development

- Complete subject-library management.
- OCR and scanned-document processing.
- Diagram and chart understanding.
- Question-paper parsing.
- Automatic marks detection.
- Multi-question answer generation.
- Improved retrieval and evaluation.
- User-friendly academic interface.