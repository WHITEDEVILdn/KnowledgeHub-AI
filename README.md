
# KnowledgeHub AI

### Intelligent Document Search & Retrieval-Augmented Generation Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![Docker](https://img.shields.io/badge/Docker-Configured-2496ED)
![Tests](https://img.shields.io/badge/Tests-51-blue)

## Overview

KnowledgeHub AI is a full-stack Retrieval-Augmented
Generation (RAG) platform that enables users to transform
PDF documents into searchable knowledge bases and interact
with them using natural language.

The application combines semantic vector search with
Google Gemini to generate context-aware answers supported
by document-level and page-level source citations.

The RAG pipeline is implemented directly using Python,
Sentence Transformers, NumPy and FAISS, without relying
on LangChain or LlamaIndex.

## Problem Statement

Finding relevant information inside lengthy documents
can be time-consuming. Traditional keyword-based search
may fail to understand the semantic meaning of a query.

KnowledgeHub AI addresses this problem by combining
semantic retrieval with grounded AI answer generation,
allowing users to discover and verify relevant information
from their own documents.

## Key Features

### Intelligent Document Processing

- Multiple PDF uploads
- Drag-and-drop file upload
- Page-wise text extraction using PyMuPDF
- Text cleaning and normalization
- Overlapping word-aware text chunking
- SHA-256 duplicate document detection
- Document deletion and library management

### Semantic Vector Search

- Sentence Transformer embeddings
- all-MiniLM-L6-v2 embedding model
- Normalized vector representations
- FAISS similarity search
- Top-4 relevant passage retrieval
- Document-specific and multi-document search
- Similarity scores and search execution time

### AI-Powered Question Answering

- Google Gemini integration
- Retrieval-augmented answer generation
- Context-grounded responses
- Individual and grouped source citations
- Expandable source passages
- Document and page references
- Handling of questions unsupported by source material

### Authentication and Data Isolation

- User registration and login
- JWT-based authentication
- Salted scrypt password hashing
- User-specific document storage
- Protected API endpoints
- Document ownership validation
- Request rate limiting

### API Reliability

- Automatic retries for temporary API failures
- Exponential backoff
- Randomized retry jitter
- Configured request timeouts
- Retry logging
- Graceful API error handling

### User Interface

- Responsive desktop and mobile layout
- Dark and light themes
- Interactive AI workspace
- Document library and statistics
- Suggested questions
- Markdown answer formatting
- Copy answer functionality
- New conversation functionality

## System Architecture

```mermaid
flowchart TD
    A[User Interface] --> B[FastAPI REST API]
    B --> C[JWT Authentication]
    C --> D[PDF Upload]
    C --> E[User Question]

    D --> F[PyMuPDF Extraction]
    F --> G[Text Cleaning]
    G --> H[Overlapping Chunking]
    H --> I[Sentence Transformer]
    I --> J[(SQLite Database)]

    E --> K[Query Embedding]
    J --> L[FAISS Vector Search]
    K --> L
    L --> M[Top 4 Relevant Passages]
    M --> N[Google Gemini]
    N --> O[Citation Filtering]
    O --> P[Grounded AI Answer]
    P --> A
```

## RAG Pipeline

### Document Ingestion

1. Upload and validate a PDF.
2. Extract text from individual pages.
3. Clean extracted text.
4. Split text into overlapping chunks.
5. Generate normalized vector embeddings.
6. Store document metadata, chunks and vectors in SQLite.

### Query Processing

1. Receive a natural language question.
2. Generate the question embedding.
3. Retrieve relevant document vectors.
4. Rank passages using FAISS similarity search.
5. Select the top four relevant passages.
6. Provide retrieved context to Gemini.
7. Generate an answer with numbered citations.
8. Return referenced source passages to the user.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python 3.11, FastAPI |
| Web Server | Uvicorn |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | JWT, scrypt |
| PDF Processing | PyMuPDF |
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Framework | Sentence Transformers |
| Vector Search | FAISS CPU |
| Numerical Computing | NumPy |
| AI Integration | Google Gemini |
| Deep Learning Runtime | PyTorch |
| Testing | Pytest, HTTPX |
| Containerization | Docker |
| Version Control | Git, GitHub |

## Project Structure

```text
KnowledgeHub-AI/
├── app/
│   ├── services/
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── gemini_service.py
│   │   ├── pdf_processor.py
│   │   └── vector_search.py
│   ├── auth.py
│   ├── config.py
│   ├── core.py
│   ├── database.py
│   ├── main.py
│   └── rag.py
├── frontend/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── app.js
│   └── index.html
├── tests/
│   ├── test_api.py
│   ├── test_gemini.py
│   └── test_rag.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Local Installation

### Prerequisites

- Python 3.11
- Git
- Google Gemini API key

### 1. Create a virtual environment

```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
```

### 2. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

```cmd
copy .env.example .env
```

Generate a secure JWT secret:

```cmd
python -c "import secrets; print(secrets.token_hex(32))"
```

Configure the following variables in `.env`:

```env
JWT_SECRET=your_generated_secret
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
DATABASE_URL=sqlite:///knowledgehub.db
```

Use a Gemini model available to your API account.

Obtain an API key from Google AI Studio:
https://aistudio.google.com/

Never commit the actual `.env` file.

### 4. Start the application

```cmd
python -m uvicorn app.main:app --reload
```

Open the application:

http://127.0.0.1:8000/

Interactive API documentation:

http://127.0.0.1:8000/docs

The embedding model is downloaded when first required.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application interface |
| GET | /health | Health check |
| POST | /api/register | Register user |
| POST | /api/login | Authenticate user |
| GET | /api/documents | List user documents |
| POST | /api/documents | Upload PDF |
| DELETE | /api/documents/{doc_id} | Delete document |
| POST | /api/search | Semantic passage search |
| POST | /api/ask | Generate grounded answer |

## Automated Testing

The test suite contains 51 automated test cases.

| Test Category | Test Cases |
|---|---:|
| RAG unit tests | 20 |
| API integration tests | 25 |
| Gemini reliability tests | 6 |
| Total | 51 |

Test coverage areas include:

- PDF extraction and text cleaning
- Text chunking and overlap
- Cosine similarity
- Citation parsing
- User authentication
- Document upload and deletion
- Duplicate detection
- Cross-user document isolation
- Search and answer endpoints
- API error handling
- Retry limits and exponential backoff

Run all tests:

```cmd
python -m pytest tests -v
```

External AI responses are mocked in automated tests.
Live Gemini functionality is verified separately through
manual application testing.

## Docker Configuration

A Dockerfile is provided for containerized deployment
using Python 3.11 and CPU-based PyTorch.

Build the image:

```bash
docker build -t knowledgehub-ai .
```

Run the container:

```bash
docker run --env-file .env -p 8000:8000 knowledgehub-ai
```

Open http://localhost:8000/

Docker build compatibility and hosting resource
requirements must be verified before live deployment.

Persistent storage is required to retain SQLite data
across container replacements.

## Security Considerations

- Credentials are managed through environment variables.
- Passwords are hashed using salted scrypt.
- Protected endpoints require authentication.
- Document queries are scoped to authenticated users.
- Duplicate uploads are detected using SHA-256.
- Retrieved document content is treated as untrusted data.
- Private files are excluded from Git and Docker contexts.

These controls provide basic application security but
do not constitute a formal security audit.

## Current Limitations

- Supports text-based PDFs; OCR is not implemented.
- FAISS index is rebuilt during retrieval.
- Optimized for relatively small document libraries.
- Conversation history is not permanently stored.
- Questions are processed independently.
- Rate limiting is maintained in process memory.
- Citation filtering validates reference numbers,
  not factual entailment.
- AI availability depends on Gemini service and quota.
- SQLite persistence depends on the hosting environment.

## Future Enhancements

- OCR support for scanned documents
- Persistent vector indexing
- Hybrid keyword and semantic search
- Retrieval reranking
- Conversation history
- PostgreSQL integration
- Streaming AI responses
- Advanced RAG evaluation
- Continuous integration and deployment

## Deployment Status

Local application: Functional

Docker configuration: Prepared

Live deployment: Pending

## Author

Vaibhav Sharma

Software Engineering | Full-Stack Development |
Artificial Intelligence | Retrieval-Augmented Generation

## Acknowledgements

- FastAPI
- Sentence Transformers
- FAISS
- Google Gemini
- PyMuPDF
- PyTorch
