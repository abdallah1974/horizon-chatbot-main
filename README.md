# SaaS RAG Platform

A production-ready Retrieval-Augmented Generation (RAG) SaaS platform for building AI-powered knowledge assistants from your own documents.

---

# Features

* Multi-tenant architecture
* Create and manage multiple knowledge bases
* Upload PDF, Markdown, and text documents
* Automatic document chunking
* Embedding generation
* ChromaDB vector database
* Semantic document retrieval
* RAG-based AI responses
* Chat history support
* Knowledge base document management
* Delete documents from both metadata storage and vector database
* RESTful APIs
* FastAPI backend
* Supabase database integration

---

# Tech Stack

## Backend

* Python
* FastAPI
* LangChain

## Database

* Supabase (PostgreSQL)

## Vector Database

* ChromaDB

## Embeddings

* FastEmbed

## LLM

* OpenAI GPT Models

## Storage

* Local Storage / Cloud Storage

---

# Project Structure

```text
app/
│
├── api/
├── core/
├── database/
├── models/
├── routers/
├── services/
├── utils/
└── main.py

chroma_db/

uploads/

requirements.txt
```

---

# How It Works

## 1. Create a Knowledge Base

Users create a new knowledge base where documents will be stored and indexed.

---

## 2. Upload Documents

Supported documents are uploaded to the platform.

Examples:

* PDF
* Markdown
* TXT

---

## 3. Document Processing

Each document is:

* Loaded
* Cleaned
* Split into chunks
* Embedded using FastEmbed
* Stored inside ChromaDB

Metadata is stored in Supabase.

---

## 4. Ask Questions

When a question is submitted:

1. The user's knowledge base is identified.
2. Relevant chunks are retrieved from ChromaDB.
3. Retrieved context is combined with the prompt.
4. The LLM generates an accurate answer.
5. Sources are returned with the response.

---

# API Overview

## Knowledge Base

* Create Knowledge Base
* Get Knowledge Bases
* Update Knowledge Base
* Delete Knowledge Base

---

## Documents

* Upload Document
* List Documents
* Delete Document

Deleting a document removes:

* Metadata from Supabase
* Associated embeddings from ChromaDB

---

## Chat

* Ask Question
* Retrieve chat history
* Continue previous conversations

---

# Architecture

```text
               Client
                  │
                  ▼
             FastAPI Backend
                  │
      ┌───────────┴───────────┐
      │                       │
      ▼                       ▼
 Supabase               ChromaDB
(Metadata)         (Vector Embeddings)
      │                       │
      └───────────┬───────────┘
                  ▼
             LangChain
                  │
                  ▼
             OpenAI LLM
```

---

# Installation

Clone the repository:

```bash
git clone <repository-url>

cd saas-rag
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=

SUPABASE_URL=
SUPABASE_KEY=

CHROMA_DB_PATH=./chroma_db
```

---

# Run the Project

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

# Future Improvements

* Authentication and authorization
* Team workspaces
* Role-based access control
* Background document processing
* Streaming responses
* Hybrid search (keyword + vector)
* Re-ranking models
* Cloud object storage
* Multiple LLM providers
* Usage analytics
* Billing and subscription management
* Dashboard for document statistics

---

# Use Cases

* Customer support chatbots
* Enterprise knowledge management
* Internal company documentation
* HR assistants
* IT help desk
* Product documentation
* Legal document search
* Training assistants
* AI-powered FAQs

---

# License

This project is intended for educational and commercial use. Update this section with your preferred license before distribution.
