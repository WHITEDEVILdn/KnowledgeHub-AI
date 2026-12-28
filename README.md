
# KnowledgeHub AI

### Intelligent Document Search & Retrieval-Augmented Generation Platform

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![Neon](https://img.shields.io/badge/Neon-Cloud_Database-00E599)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![ONNX](https://img.shields.io/badge/ONNX-Runtime-005CED)
![FastEmbed](https://img.shields.io/badge/FastEmbed-Embeddings-orange)
![Vercel](https://img.shields.io/badge/Vercel-Deployment-black?logo=vercel)
![Docker](https://img.shields.io/badge/Docker-Configured-2496ED?logo=docker)
![Tests](https://img.shields.io/badge/Tests-51%20Passed-brightgreen)
![Optimization](https://img.shields.io/badge/Local_Memory_Reduction-62.15%25-brightgreen)

---

## Live Demo

**[Launch KnowledgeHub AI](https://knowledgehub-ai-ten.vercel.app/)**

**[GitHub Repository](https://github.com/WHITEDEVILdn/KnowledgeHub-AI)**

| Service | Platform |
|---|---|
| Application Hosting | Vercel |
| Cloud Database | Neon PostgreSQL |
| AI Engine | Google Gemini |
| Embedding Runtime | ONNX Runtime |
| Vector Search | FAISS |

The application is designed to allow users to register,
upload PDF documents, perform semantic searches and
generate AI-powered answers with verifiable citations.

Initial requests may take longer due to serverless cold
starts and embedding model initialization.

The production RAG workflow has been successfully
validated on Vercel, including PDF upload, ONNX
embedding generation, semantic retrieval, Gemini
answer generation and page-level source citations.

---

## Overview

KnowledgeHub AI is a full-stack Retrieval-Augmented
Generation (RAG) platform that transforms PDF documents
into searchable knowledge bases.

Users can interact with uploaded documents using natural
language, retrieve semantically relevant passages and
generate context-grounded AI responses with document-level
and page-level citations.

The RAG pipeline is implemented directly using Python,
FastEmbed, ONNX Runtime, NumPy and FAISS, without relying
on LangChain or LlamaIndex.

The original PyTorch embedding engine was migrated to
ONNX Runtime, achieving a 62.15% reduction in measured
local embedding-process memory.

The application supports persistent cloud storage through
Neon PostgreSQL and lightweight local development
through SQLite.

## Engineering Highlights

- Custom end-to-end RAG pipeline
- No LangChain or LlamaIndex dependency
- 384-dimensional semantic embeddings
- FAISS-based vector similarity search
- Context-grounded Gemini AI responses
- Document-level and page-level citations
- PostgreSQL cloud database integration
- JWT authentication and user-specific data isolation
- 51 passing automated tests in local regression testing
- 62.15% measured local embedding-memory reduction
- Automatic API retries with exponential backoff
- Responsive and interactive frontend
- Vercel serverless deployment configuration
- Docker-based deployment configuration

## Problem Statement

Finding relevant information inside lengthy documents
can be time-consuming.

Traditional keyword-based search may fail to understand
the semantic meaning of natural language questions.

General-purpose AI chatbots may also generate responses
without access to a user's specific documents.

KnowledgeHub AI addresses these problems by combining
semantic retrieval with grounded AI answer generation,
allowing users to discover, understand and verify
information from their own documents.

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
- PDF size and page-count validation

### Semantic Vector Search

- all-MiniLM-L6-v2 embedding model
- FastEmbed with ONNX Runtime
- 384-dimensional vector representations
- Float32 normalized embeddings
- FAISS similarity search
- Top-4 relevant passage retrieval
- Document-specific and multi-document search
- Similarity score visualization
- Search execution time

### AI-Powered Question Answering

- Google Gemini integration
- Retrieval-augmented answer generation
- Context-grounded responses
- Individual and grouped source citations
- Expandable source passages
- Document and page references
- Handling of unsupported questions
- Markdown-formatted responses

### Authentication and Security

- User registration and login
- JWT-based authentication
- Salted scrypt password hashing
- User-specific document storage
- Protected API endpoints
- Document ownership validation
- Basic request rate limiting
- Environment-based secret management

### Persistent Cloud Database

- Neon PostgreSQL integration
- SQLAlchemy ORM
- Psycopg 3 database driver
- Connection pooling through Neon
- Persistent user accounts
- Persistent document metadata
- Persistent chunk and vector storage
- SQLite support for local development

### API Reliability

- Automatic retries for temporary Gemini failures
- Exponential backoff
- Randomized retry jitter
- Configured request timeouts
- Retry logging
- Graceful API error handling

### Interactive User Interface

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

---

## System Architecture

```mermaid
flowchart TD
    U[User / Browser] --> V[Vercel Hosting]

    subgraph APP[KnowledgeHub AI]
        V --> F[HTML CSS JavaScript]
        F --> A[FastAPI REST API]
        A --> AUTH[JWT Authentication]

        AUTH --> UP[PDF Upload]
        AUTH --> Q[User Question]

        UP --> PDF[PyMuPDF Extraction]
        PDF --> CLEAN[Text Cleaning]
        CLEAN --> CHUNK[Overlapping Chunking]
        CHUNK --> EMB[FastEmbed ONNX Runtime]

        Q --> QE[Query Embedding]
        QE --> SEARCH[FAISS Similarity Search]

        SEARCH --> TOP[Top 4 Relevant Passages]
        TOP --> GEMINI[Google Gemini]
        GEMINI --> CITE[Citation Filtering]
        CITE --> ANSWER[Grounded AI Answer]
        ANSWER --> F
    end

    EMB --> DB[(Neon PostgreSQL)]
    DB --> SEARCH
    AUTH --> DB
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
8. Store document metadata, chunks and vectors
   in the database.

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

### RAG Data Flow

```mermaid
flowchart LR
    A[PDF] --> B[Text Extraction]
    B --> C[Chunks]
    C --> D[Embeddings]
    D --> E[(Database)]

    F[Question] --> G[Query Vector]
    G --> H[FAISS Search]
    E --> H

    H --> I[Relevant Context]
    I --> J[Gemini]
    J --> K[Answer with Citations]
```

---

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| Local Python Runtime | Python 3.11 |
| Cloud Python Configuration | Python 3.12 |
| Web Server | Uvicorn |
| Cloud Database | Neon PostgreSQL |
| Local Database | SQLite |
| ORM | SQLAlchemy |
| PostgreSQL Driver | Psycopg 3 |
| Authentication | JWT |
| Password Hashing | scrypt |
| PDF Processing | PyMuPDF |
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Library | FastEmbed |
| Inference Runtime | ONNX Runtime |
| Vector Search | FAISS CPU |
| Numerical Computing | NumPy |
| AI Integration | Google Gemini |
| Testing | Pytest, HTTPX |
| Cloud Hosting | Vercel |
| Containerization | Docker |
| Version Control | Git, GitHub |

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
| Model caching | Writable temporary directory |

Normalized vector representations allow inner-product
similarity search to operate as cosine similarity.

---

## Performance Optimization

The original embedding engine used PyTorch and Sentence
Transformers.

It was migrated to FastEmbed and ONNX Runtime to reduce
memory consumption and improve suitability for
resource-constrained deployment environments.

### Local Memory Benchmark

| Metric | Original PyTorch | Optimized ONNX |
|---|---:|---:|
| Process memory | 514.59 MiB | 194.75 MiB |
| Embedding dimensions | 384 | 384 |
| Memory saved | - | 319.84 MiB |
| Memory reduction | - | 62.15% |

### Memory Comparison

```text
PyTorch       514.59 MiB  ██████████████████████████
ONNX Runtime  194.75 MiB  ██████████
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
- Writable model cache configuration for serverless hosting

### Benchmark Conditions

Memory measurements were collected using standalone
Python processes on Windows with a single-sentence
embedding workload.

The measurements represent process resident memory after
embedding generation, not peak memory, complete
application memory or production cloud memory usage.

Actual performance depends on hardware, operating
system, document size and concurrent requests.

---

## Semantic Retrieval Validation

The optimized embedding engine was tested using a
natural language query and three candidate passages.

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

The application was tested using a technical research
paper containing device performance metrics.

| Parameter | Expected | Generated Answer |
|---|---|---|
| Recognition accuracy | 100% in controlled testing | 100% |
| Bluetooth range | 10 metres line-of-sight | 10 metres |
| Battery life | 4.2 hours | 4.2 hours |
| Response latency | 850 ms | 850 ms |

The application successfully retrieved relevant passages
and generated answers supported by the uploaded document.

The same document workflow was tested after migration
to Neon PostgreSQL.

This validates the tested document workflow but does
not establish universal answer accuracy.

## PostgreSQL Integration Validation

| Validation | Result |
|---|---|
| PostgreSQL connection | Passed |
| Database table initialization | Passed |
| User registration | Passed |
| PDF upload | Passed |
| Vector storage | Passed |
| Semantic retrieval | Passed |
| Gemini answer generation | Passed |
| Source citation retrieval | Passed |
| Persistence after server restart | Passed |

A semantic search performed using the remote PostgreSQL
database returned four relevant passages in 532 ms.

This is a single observed local-to-cloud retrieval
measurement, not a production latency benchmark.

---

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
├── .python-version
├── .vercelignore
├── Dockerfile
├── requirements.txt
├── vercel.json
└── README.md
```

---

## Local Installation

### Prerequisites

- Python 3.11
- Git
- Google Gemini API key
- Internet connection for initial model download
- Neon account for optional PostgreSQL integration

### 1. Clone the Repository

```bash
git clone https://github.com/WHITEDEVILdn/KnowledgeHub-AI.git
cd KnowledgeHub-AI
```

### 2. Create a Virtual Environment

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

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

### 4. Configure Environment Variables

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

Never commit actual environment files or credentials.

### 5. Configure PostgreSQL (Optional)

Create a PostgreSQL database using Neon:

https://console.neon.tech/

Copy the database connection string and use the
SQLAlchemy Psycopg driver prefix.

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@HOST/DATABASE?sslmode=require&channel_binding=require
```

Replace the placeholders with actual database
connection details.

The application automatically creates its required
database tables using SQLAlchemy.

Existing SQLite data is not automatically migrated
to PostgreSQL.

### 6. Start the Application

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

---

## How to Use

1. Open the application.
2. Register a new account or log in.
3. Upload a text-based PDF document.
4. Wait for document processing to complete.
5. Select a specific document or all documents.
6. Enter a natural language question.
7. Choose Search Passages for semantic retrieval.
8. Choose Ask AI for a generated answer.
9. Expand source citations to verify the response.
10. Copy the answer or start a new conversation.

### Example Questions

- Summarize this document.
- What are the key findings?
- Explain the methodology used.
- What are the main conclusions?
- What are the limitations of this research?
- List the important performance metrics.
- Explain the proposed system architecture.

### Supported Documents

| Property | Limit |
|---|---|
| File type | PDF |
| Maximum file size | 4 MB |
| Maximum pages | 300 |
| Text-based PDFs | Supported |
| Scanned image-only PDFs | Not supported |
| Password-protected PDFs | Not supported |

---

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

### Example Search Request

```json
{
  "question": "What are the main findings?",
  "document_id": null
}
```

A null document ID searches across all documents
belonging to the authenticated user.

### Example AI Request

```json
{
  "question": "Summarize the uploaded document",
  "document_id": 1
}
```

### Authentication Header

```http
Authorization: Bearer YOUR_JWT_TOKEN
```

Interactive API documentation is available at `/docs`.

---

## Database Design

KnowledgeHub AI uses SQLAlchemy ORM with Neon PostgreSQL
for persistent cloud storage and SQLite for local
development.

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

### Entity Relationship Diagram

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

### Database Storage Strategy

The application stores document metadata, extracted
text chunks and normalized vector embeddings.

FAISS performs similarity search over the retrieved
vectors belonging to the authenticated user.

PostgreSQL provides persistent storage independently
of the serverless application lifecycle.

---

## Automated Testing

The project includes 51 automated test cases covering
core RAG components, API functionality and Gemini
service reliability.

### Test Results

| Test Category | Test Cases |
|---|---:|
| RAG unit tests | 20 |
| API integration tests | 25 |
| Gemini reliability tests | 6 |
| Total | 51 |
| Passed | 51 |
| Failed | 0 |

### Regression Test History

| Test Run | Result | Duration |
|---|---|---:|
| After ONNX optimization | 51 passed | 4.88 seconds |
| After PostgreSQL and Vercel changes | 51 passed | 7.69 seconds |
| Final repeated local regression | 51 passed | 8.24 seconds |

### Latest Test Output

```text
................................................... [100%]
51 passed in 8.24s
```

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

External AI responses and selected embedding and
retrieval operations are mocked in automated tests.

API integration tests use an isolated SQLite database.

Real embedding inference, PostgreSQL connectivity
and live Gemini functionality were validated separately.

A 100% test pass rate does not imply 100% code coverage
or universal AI answer accuracy.

---

## Cloud Deployment

### Deployment Architecture

```mermaid
flowchart TD
    A[User Browser] --> B[Vercel]

    subgraph VERCEL[Serverless Application]
        B --> C[Frontend]
        C --> D[FastAPI Backend]
        D --> E[ONNX Embedding Engine]
        E --> F[FAISS Retrieval]
    end

    D <--> G[(Neon PostgreSQL)]
    F --> H[Google Gemini API]
    H --> D
    D --> C

    I[GitHub Repository] --> B
```

### Vercel Configuration

The application includes:

- FastAPI framework configuration
- Python runtime version configuration
- Frontend asset inclusion
- Deployment file exclusions
- Singapore function region configuration
- Extended function execution duration configuration
- Writable temporary model cache
- Environment-based credentials
- GitHub deployment integration

### Deployment Files

| File | Purpose |
|---|---|
| vercel.json | Vercel deployment configuration |
| .python-version | Cloud Python runtime selection |
| .vercelignore | Deployment upload exclusions |
| requirements.txt | Python dependencies |
| .env.example | Environment configuration template |

### Required Environment Variables

| Variable | Purpose |
|---|---|
| JWT_SECRET | JWT signing secret |
| GEMINI_API_KEY | Google Gemini authentication |
| GEMINI_MODEL | Gemini model selection |
| DATABASE_URL | PostgreSQL connection string |
| HF_HUB_DISABLE_XET | Disable Xet model downloads (1) |
| HF_HOME | Hugging Face cache (/tmp/huggingface) |
| FASTEMBED_CACHE_PATH | Embedding cache (/tmp/knowledgehub-fastembed) |

Configure these variables securely through the
Vercel project dashboard.

Actual credentials must never be committed to GitHub.

### Deploy Using Vercel CLI

Install Vercel CLI if required:

```bash
npm install -g vercel
```

Authenticate:

```bash
vercel login
```

Link the project:

```bash
vercel link
```

Configure the required production environment
variables before deployment.

Deploy to production:

```bash
vercel --prod
```

Alternatively, connect the GitHub repository to Vercel
for automatic deployments when changes are pushed.

### Production URL

https://knowledgehub-ai-ten.vercel.app/

### Serverless Considerations

- Initial model loading may increase cold-start latency.
- Temporary model caches may be recreated.
- PostgreSQL is used for persistent cloud data.
- PDF uploads are limited to 4 MB.
- Hosting resource limits depend on the selected plan.
- AI generation depends on Gemini availability and quota.
- In-memory rate limiting is not shared across instances.

---

## Docker Configuration

The application also includes a Dockerfile configured
for lightweight CPU-based deployment using Python 3.11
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

Docker is an alternative deployment option and is not
required for the Vercel deployment.

Docker build compatibility must be verified separately.

Persistent storage is required when using SQLite
across container replacements.

---

## Security Considerations

KnowledgeHub AI implements several application-level
security controls:

- Credentials managed through environment variables
- Salted scrypt password hashing
- JWT authentication for protected endpoints
- User-specific document queries
- Document ownership validation
- SHA-256 duplicate upload detection
- PDF file validation
- Maximum upload size of 4 MB
- Maximum document length of 300 pages
- Basic request rate limiting
- Untrusted document context handling
- Private file exclusions from Git and deployment contexts

The public application uses its own authentication
system rather than requiring visitors to authenticate
with Vercel.

Users must register or log in before accessing their
document library and protected RAG functionality.

These controls provide basic application security but
do not constitute a formal security audit.

Users should avoid uploading confidential or sensitive
documents to a public demonstration application.

---

## Engineering Decisions

### Why Custom RAG Instead of LangChain?

Implementing the retrieval pipeline directly provides
greater visibility into text processing, embeddings,
vector similarity search, prompt construction and
citation handling.

This approach demonstrates the underlying engineering
concepts rather than relying entirely on framework
abstractions.

### Why ONNX Runtime?

ONNX Runtime provides a lightweight inference approach
for CPU-based semantic embeddings.

The migration reduced measured local embedding-process
memory by 62.15%.

### Why FAISS?

FAISS provides efficient vector similarity search and
supports retrieval using normalized embedding vectors.

It allows the application to retrieve semantically
relevant passages rather than relying only on exact
keyword matching.

### Why PostgreSQL?

PostgreSQL provides persistent relational storage
independently of the serverless application lifecycle.

Neon allows the application to store user accounts,
document metadata, text chunks and vector embeddings
in a remotely hosted database.

### Why SQLite?

SQLite simplifies local development without requiring
a separate database server.

SQLAlchemy allows the application to support both
SQLite and PostgreSQL through environment configuration.

### Why Google Gemini?

Gemini provides language generation capabilities for
answering questions using retrieved document context.

The application supplies relevant passages and requests
source-grounded responses.

### Why FastAPI?

FastAPI provides a Python backend with input validation,
dependency injection, REST API development and automatic
interactive API documentation.

### Why Vercel?

Vercel provides serverless application hosting and
GitHub-based deployment integration.

Using a separate persistent PostgreSQL database avoids
relying on the temporary serverless filesystem for
application data.

---

## Current Limitations

- Supports text-based PDFs; OCR is not implemented.
- PDF preview is not implemented.
- Maximum PDF upload size is 4 MB.
- FAISS index is rebuilt during retrieval.
- Optimized for relatively small document libraries.
- Conversation history is not permanently stored.
- Questions are processed independently.
- Rate limiting is maintained in process memory.
- Rate limits are not distributed across instances.
- Citation filtering validates reference numbers,
  not factual entailment.
- Text cleaning may alter some genuinely hyphenated
  words across line breaks.
- AI availability depends on Gemini service and quota.
- Serverless cold starts may increase response latency.
- Model caches may be recreated between instances.
- Embeddings must be regenerated when changing to an
  incompatible embedding model or representation.
- Production concurrency and cloud memory consumption
  have not been benchmarked.
- The application has not undergone a formal security audit.

## Future Enhancements

- OCR support for scanned documents
- PDF preview with highlighted source passages
- Persistent vector indexing
- PostgreSQL pgvector integration
- Hybrid keyword and semantic search
- Retrieval reranking
- Persistent conversation history
- Multi-turn contextual conversations
- Streaming AI responses
- Advanced RAG evaluation
- Distributed rate limiting
- Email verification
- Document sharing
- Administrative analytics
- Continuous integration and deployment

---

## Deployment Status

| Component | Status |
|---|---|
| Backend application | Functional locally |
| Frontend application | Functional locally |
| Custom RAG pipeline | Tested |
| ONNX embedding engine | Integrated and tested |
| Memory optimization | Locally benchmarked |
| Gemini integration | Manually verified |
| Automated test suite | 51/51 passed locally |
| Neon PostgreSQL | Connected and tested |
| Database persistence | Verified after restart |
| Docker configuration | Prepared |
| GitHub repository | Published |
| Vercel project | Configured |
| Production domain | Assigned |
| Full production RAG workflow | Verified |
| Production PDF upload | Verified |
| Production ONNX embedding generation | Verified |
| Production semantic retrieval | Verified |
| Production Gemini answer generation | Verified |
| Production source citations | Verified |

---

## Project Achievements

| Engineering Metric | Result |
|---|---|
| Local embedding memory reduction | 62.15% |
| Local process memory saved | 319.84 MiB |
| Automated tests passed | 51/51 |
| Local test pass rate | 100% |
| Application API endpoints | 9 |
| Embedding dimensions | 384 |
| Retrieved passages per query | Up to 4 |
| Supported databases | PostgreSQL and SQLite |
| Deployment configurations | Vercel and Docker |
| RAG framework dependency | None |

---

## Author

### Vaibhav Sharma

Software Engineering | Full-Stack Development |
Artificial Intelligence | Retrieval-Augmented Generation

- GitHub: https://github.com/WHITEDEVILdn
- Project: https://github.com/WHITEDEVILdn/KnowledgeHub-AI
- Live Demo: https://knowledgehub-ai-ten.vercel.app/

---

## Acknowledgements

- Python
- FastAPI
- FastEmbed
- ONNX Runtime
- FAISS
- Google Gemini
- PyMuPDF
- NumPy
- SQLAlchemy
- Psycopg
- PostgreSQL
- Neon
- Hugging Face
- Vercel
- Docker
- Pytest

---

KnowledgeHub AI demonstrates the practical integration
of software engineering, information retrieval,
AI-powered question answering, performance optimization,
database engineering, automated testing, API security
and cloud application deployment.
