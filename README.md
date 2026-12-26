
# KnowledgeHub AI

### Intelligent Document Search & Retrieval-Augmented Generation Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57)
![ONNX](https://img.shields.io/badge/ONNX-Runtime-005CED)
![FastEmbed](https://img.shields.io/badge/FastEmbed-Embeddings-orange)
![Docker](https://img.shields.io/badge/Docker-Configured-2496ED)
![Tests](https://img.shields.io/badge/Test_Cases-51-blue)
![Optimization](https://img.shields.io/badge/Local_Memory_Reduction-62.15%25-brightgreen)

## Overview

KnowledgeHub AI is a full-stack Retrieval-Augmented
Generation (RAG) platform that enables users to transform
PDF documents into searchable knowledge bases and interact
with them using natural language.

The application combines semantic vector search with
Google Gemini to generate context-aware answers supported
by document-level and page-level source citations.

The RAG pipeline is implemented directly using Python,
FastEmbed, ONNX Runtime, NumPy and FAISS, without relying
on LangChain or LlamaIndex.

The embedding engine has been optimized for
resource-constrained environments, achieving a 62.15%
reduction in measured local embedding-process memory
compared with the original PyTorch implementation.

## Project Highlights

- Custom end-to-end RAG pipeline
- Memory-efficient ONNX embedding inference
- 384-dimensional semantic embeddings
- FAISS-based vector similarity search
- Context-grounded Gemini AI responses
- Document-level and page-level citations
- JWT authentication and user-specific data isolation
- 51 automated test cases
- Automatic API retries with exponential backoff
- Responsive interactive frontend
- Docker-ready application configuration

## Problem Statement

Finding relevant information inside lengthy documents
can be time-consuming. Traditional keyword-based search
may fail to understand the semantic meaning of a query.

General-purpose AI chatbots may also generate answers
without access to the user's specific documents.

KnowledgeHub AI addresses these problems by combining
semantic retrieval with grounded AI answer generation,
allowing users to discover and verify relevant information
from their own documents.

## Key Features

### Intelligent Document Processing

- Multiple PDF uploads
- Drag-and-drop file upload
- Page-wise text extraction using PyMuPDF
- Text cleaning and normalization
- Line-break hyphenation removal
- Overlapping word-aware text chunking
- SHA-256 duplicate document detection
- Document deletion and library management
- Document, page and chunk statistics

### Semantic Vector Search

- all-MiniLM-L6-v2 embedding model
- FastEmbed with ONNX Runtime
- 384-dimensional vector representations
- Float32 normalized embeddings
- FAISS similarity search
- Top-4 relevant passage retrieval
- Document-specific and multi-document search
- Similarity scores
- Search execution time

### AI-Powered Question Answering

- Google Gemini integration
- Retrieval-augmented answer generation
- Context-grounded responses
- Individual and grouped source citations
- Expandable source passages
- Document and page references
- Handling of questions unsupported by source material
- Markdown-formatted responses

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
- Expandable source cards
- Upload progress indicators
- User feedback notifications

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
    H --> I[FastEmbed / ONNX Runtime]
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

### Stage 1: Document Ingestion

1. Upload and validate a PDF document.
2. Check for duplicate files using SHA-256.
3. Extract text from individual pages.
4. Clean and normalize extracted text.
5. Split text into overlapping chunks.
6. Generate semantic embeddings using FastEmbed.
7. Normalize embeddings into float32 vectors.
8. Store document metadata, chunks and vectors in SQLite.

### Stage 2: Semantic Retrieval

1. Receive a natural language question.
2. Generate the question embedding.
3. Retrieve vectors belonging to the authenticated user.
4. Apply the selected document filter when required.
5. Rank passages using FAISS similarity search.
6. Select up to four relevant passages.

### Stage 3: Answer Generation

1. Construct a prompt containing retrieved passages.
2. Send the question and context to Google Gemini.
3. Generate a context-grounded answer.
4. Extract numbered source references.
5. Filter citations against retrieved sources.
6. Return the answer and referenced passages.

## Embedding Configuration

| Parameter | Configuration |
|---|---|
| Model | all-MiniLM-L6-v2 |
| Inference engine | ONNX Runtime |
| Embedding library | FastEmbed |
| Vector dimensions | 384 |
| Data type | float32 |
| Normalization | L2 normalization |
| Batch size | 8 |
| Inference threads | 2 |
| Chunk size | 800 characters |
| Target chunk overlap | 150 characters |
| Retrieval strategy | FAISS inner product |
| Maximum retrieved passages | 4 |

Normalized vector representations allow inner-product
similarity search to operate as cosine similarity.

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
| Embedding Library | FastEmbed |
| Inference Runtime | ONNX Runtime |
| Vector Search | FAISS CPU |
| Numerical Computing | NumPy |
| AI Integration | Google Gemini |
| Testing | Pytest, HTTPX |
| Containerization | Docker |
| Version Control | Git, GitHub |

## Performance Optimization

The original embedding engine used PyTorch and Sentence
Transformers. It was migrated to FastEmbed and ONNX Runtime
to reduce memory consumption and improve suitability
for resource-constrained deployment environments.

### Local Memory Benchmark

| Metric | Original PyTorch | Optimized ONNX |
|---|---:|---:|
| Process memory | 514.59 MB | 194.75 MB |
| Embedding dimensions | 384 | 384 |
| Memory saved | - | 319.84 MB |
| Memory reduction | - | 62.15% |

### Memory Comparison

```text
PyTorch       514.59 MB  ██████████████████████████
ONNX Runtime  194.75 MB  ██████████
```

### Optimization Techniques

- ONNX-based CPU inference
- Lazy model initialization
- Cached embedding model
- Reduced embedding batch size from 32 to 8
- Two-thread inference configuration
- Float32 normalized vector representations
- Removal of heavyweight PyTorch deployment dependencies
- Lightweight Python Docker base image

### Benchmark Conditions

The memory measurements were collected using standalone
Python processes on Windows with the same single-sentence
embedding input.

The measurements represent process resident memory after
embedding generation, not peak memory, complete application
memory or production cloud memory consumption.

Actual deployment performance depends on hardware,
operating system, document size and concurrent requests.

## Semantic Retrieval Validation

The optimized embedding engine was tested using a natural
language query and three candidate passages.

Query:

> What is the battery life?

| Candidate Passage | Cosine Similarity |
|---|---:|
| The device operates for 4.2 hours on a single charge. | 0.4577 |
| The device uses an Arduino UNO microcontroller. | 0.1893 |
| The capital of India is New Delhi. | -0.0034 |

The battery-related passage was correctly ranked first,
demonstrating basic semantic retrieval functionality.

These results represent a small functional validation,
not a comprehensive retrieval-quality benchmark.

## End-to-End RAG Validation

The optimized application was tested using a technical
research paper containing device performance metrics.

| Parameter | Expected | Generated Answer |
|---|---|---|
| Recognition accuracy | 100% in controlled testing | 100% |
| Bluetooth range | 10 metres | 10 metres |
| Battery life | 4.2 hours | 4.2 hours |
| Response latency | 850 ms | 850 ms |

The application successfully retrieved relevant passages
and generated answers supported by the uploaded document.

This validates the tested document workflow but does not
establish universal answer accuracy.

## Project Structure

```text
KnowledgeHub-AI/
├── app/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── chunker.py
│   │   ├── embeddings.py
│   │   ├── gemini_service.py
│   │   ├── pdf_processor.py
│   │   └── vector_search.py
│   ├── __init__.py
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
- Internet connection for initial model download

### 1. Clone the repository

```bash
git clone https://github.com/WHITEDEVILdn/KnowledgeHub-AI.git
cd KnowledgeHub-AI
```

### 2. Create a virtual environment

Windows Command Prompt:

```cmd
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
```

Linux or macOS:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

### 4. Configure environment variables

Windows:

```cmd
copy .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Configure the following variables in `.env`:

```env
JWT_SECRET=your_generated_secret
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
DATABASE_URL=sqlite:///knowledgehub.db
```

Obtain a Gemini API key from Google AI Studio:

https://aistudio.google.com/

Use a Gemini model available to your API account.

Never commit the actual `.env` file or API credentials.

### 5. Start the application

```bash
python -m uvicorn app.main:app --reload
```

Application:

http://127.0.0.1:8000/

Interactive Swagger API documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

The embedding model is downloaded automatically when
first required.

## How to Use

1. Register a new account or log in.
2. Upload a text-based PDF document.
3. Wait for document processing to complete.
4. Select a specific document or all documents.
5. Enter a natural language question.
6. Choose Search Passages for semantic retrieval.
7. Choose Ask AI for a generated answer.
8. Expand the source citations to verify the response.
9. Copy the answer or start a new conversation.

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

Protected endpoints require a valid JWT bearer token.

## Database Design

The application uses SQLite with SQLAlchemy ORM.

### Users

Stores user account information:

- User ID
- Email address
- Salted password hash

### Documents

Stores document metadata:

- Document ID
- Owner user ID
- Document name
- SHA-256 digest
- Page count

### Chunks

Stores searchable document passages:

- Chunk ID
- Document ID
- Page number
- Extracted text
- Binary vector embedding

### Entity Relationships

```mermaid
erDiagram
    USERS ||--o{ DOCUMENTS : owns
    DOCUMENTS ||--o{ CHUNKS : contains

    USERS {
        int id PK
        string email
        string password
    }

    DOCUMENTS {
        int id PK
        int user_id FK
        string name
        string digest
        int pages
    }

    CHUNKS {
        int id PK
        int document_id FK
        int page
        string text
        binary vector
    }
```

## Automated Testing

The project includes 51 automated test cases covering
core RAG components, API functionality and Gemini
service reliability.

| Test Category | Test Cases |
|---|---:|
| RAG unit tests | 20 |
| API integration tests | 25 |
| Gemini reliability tests | 6 |
| Total | 51 |

### RAG Unit Testing

- PDF extraction
- Text cleaning
- Line-break hyphenation removal
- Chunk size and overlap
- Empty-input handling
- Cosine similarity
- Individual and grouped citation parsing

### API Integration Testing

- Health check
- User registration
- User login
- Input validation
- Password hashing
- Protected endpoint access
- PDF upload
- Invalid file handling
- Duplicate document detection
- Document listing and deletion
- Cross-user document isolation
- Semantic search endpoint
- AI answer endpoint
- API error handling

### Gemini Reliability Testing

- Successful API response
- Temporary service failure recovery
- Rate-limit recovery
- Maximum retry attempts
- Non-retryable errors
- Exponential backoff delays

### Run All Tests

```bash
python -m pytest tests -v
```

### Run Individual Test Modules

```bash
python -m pytest tests/test_rag.py -v
python -m pytest tests/test_api.py -v
python -m pytest tests/test_gemini.py -v
```

External AI responses and selected embedding and retrieval
operations are mocked in automated tests.

Real embedding inference and live Gemini functionality
are tested separately through manual validation.

## Docker Configuration

The application includes a Dockerfile configured for
lightweight CPU-based deployment using Python 3.11
and ONNX Runtime.

### Container Features

- Python 3.11 slim base image
- CPU-based ONNX inference
- Non-root application user
- Environment-based configuration
- Dynamic hosting port
- Dedicated model cache directories
- Limited CPU inference threads
- Exclusion of private files from the build context

### Build Docker Image

```bash
docker build -t knowledgehub-ai .
```

### Run Docker Container

```bash
docker run --env-file .env -p 8000:8000 knowledgehub-ai
```

Open:

http://localhost:8000/

Docker build compatibility and actual hosting resource
requirements must be verified before production deployment.

Persistent storage is required to retain SQLite data
across container replacements.

## Security Considerations

- Credentials are managed through environment variables.
- Passwords are hashed using salted scrypt.
- Protected endpoints require JWT authentication.
- Document queries are scoped to authenticated users.
- Document ownership is validated before deletion.
- Duplicate uploads are detected using SHA-256.
- PDF uploads are validated.
- Uploaded documents are limited to 10 MB and 300 pages.
- Request rate limiting is implemented.
- Retrieved document content is treated as untrusted data.
- Private files are excluded from Git and Docker contexts.

These controls provide basic application security but
do not constitute a formal security audit.

## Engineering Decisions

### Why Custom RAG Instead of LangChain?

Implementing the retrieval pipeline directly provides
greater visibility into text processing, embeddings,
vector similarity search, prompt construction and
citation handling.

### Why ONNX Runtime?

ONNX Runtime provides a lightweight inference approach
for CPU-based semantic embeddings. The migration reduced
measured local embedding-process memory by 62.15%.

### Why FAISS?

FAISS provides efficient vector similarity search and
supports retrieval using normalized embedding vectors.

### Why SQLite?

SQLite simplifies local development and deployment
for a small-scale application without requiring a
separate database server.

### Why Google Gemini?

Gemini provides language generation capabilities for
answering questions using retrieved document context.

## Current Limitations

- Supports text-based PDFs; OCR is not implemented.
- PDF preview is not implemented.
- FAISS index is rebuilt during retrieval.
- Optimized for relatively small document libraries.
- Conversation history is not permanently stored.
- Questions are processed independently.
- Rate limiting is maintained in process memory.
- Citation filtering validates reference numbers,
  not factual entailment.
- Text cleaning may alter some genuinely hyphenated
  words across line breaks.
- AI availability depends on Gemini service and quota.
- SQLite persistence depends on the hosting environment.
- Embeddings must be regenerated when changing to an
  incompatible embedding model or representation.
- Production concurrency and cloud memory usage have
  not been benchmarked.

## Future Enhancements

- OCR support for scanned documents
- PDF preview with highlighted source passages
- Persistent vector indexing
- Hybrid keyword and semantic search
- Retrieval reranking
- Conversation history
- PostgreSQL integration
- Streaming AI responses
- Advanced RAG evaluation
- Distributed rate limiting
- Document sharing
- Continuous integration and deployment

## Deployment Status

| Component | Status |
|---|---|
| Backend application | Functional locally |
| Frontend application | Functional locally |
| Custom RAG pipeline | Tested locally |
| ONNX embedding engine | Integrated and tested |
| Memory optimization | Locally benchmarked |
| Gemini integration | Manually verified |
| Automated test suite | Implemented |
| Docker configuration | Prepared |
| GitHub repository | Published |
| Live cloud deployment | Pending |

## Author

**Vaibhav Sharma**

Software Engineering | Full-Stack Development |
Artificial Intelligence | Retrieval-Augmented Generation

GitHub:
https://github.com/WHITEDEVILdn

Project Repository:
https://github.com/WHITEDEVILdn/KnowledgeHub-AI

## Acknowledgements

- FastAPI
- FastEmbed
- ONNX Runtime
- FAISS
- Google Gemini
- PyMuPDF
- NumPy
- SQLAlchemy
- Hugging Face
- Sentence Transformers

---

KnowledgeHub AI demonstrates the practical integration
of software engineering, information retrieval,
AI-powered question answering, performance optimization,
API security and containerized application development.
