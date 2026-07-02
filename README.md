# Horizon RAG Chatbot

An AI-powered Retrieval-Augmented Generation (RAG) chatbot designed to answer customer and employee questions using company knowledge stored in PDF documents.

Built with FastAPI, LangChain, ChromaDB, FastEmbed, and Groq-hosted Llama models.

---

## Overview

This project transforms company documentation into a searchable knowledge base. User questions are matched against relevant document sections using vector embeddings, and a Large Language Model (LLM) generates accurate, context-aware responses.

The system is ideal for:

* Customer Support Automation
* Internal Knowledge Management
* Travel & Tourism Information Systems
* Company Policy Assistance
* FAQ Automation

---

## Features

* PDF document ingestion
* Automatic text chunking and preprocessing
* FastEmbed vector embeddings
* ChromaDB vector database
* Retrieval-Augmented Generation (RAG)
* Groq LLM integration
* FastAPI REST API
* Persistent vector storage
* Source document retrieval
* Easy deployment and customization

---

## Tech Stack

### Backend

* FastAPI
* Python 3.10+

### AI & RAG

* LangChain
* FastEmbed
* ChromaDB
* Groq API
* Llama 3.3 70B Versatile

### Document Processing

* PyPDF
* RecursiveCharacterTextSplitter

---

## Project Structure

```text
horizon-rag-chatbot/
│
├── app.py
├── main.py
├── requirements.txt
├── .env
├── README.md
│
├── data/
│   └── Horizon_Knowledge_Base.pdf
│
├── chroma_db/
│
└── venv/
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/horizon-rag-chatbot.git
cd horizon-rag-chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com

---

## Add Knowledge Base Documents

Place your PDF documents inside:

```text
data/
```

Example:

```text
data/Horizon_Knowledge_Base.pdf
```

The system will automatically:

1. Load the PDF
2. Split text into chunks
3. Generate embeddings
4. Store vectors in ChromaDB

---

## Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Usage

### Ask a Question

**POST**

```http
/api/ask
```

### Request

```json
{
  "question": "What travel packages are available?"
}
```

### Response

```json
{
  "answer": "We offer domestic and international travel packages...",
  "sources": [
    "Horizon_Knowledge_Base.pdf"
  ]
}
```

---

## How RAG Works

1. User submits a question
2. Question is converted into an embedding
3. ChromaDB retrieves relevant document chunks
4. Retrieved context is passed to the LLM
5. LLM generates an informed answer
6. Response is returned to the user

This approach reduces hallucinations and ensures answers are grounded in company documentation.

---

## Future Improvements

* Conversation memory
* Multi-document support
* User authentication
* Admin dashboard
* Source citations
* Hybrid search (keyword + vector)
* Docker deployment
* Streaming responses
* Multilingual support

---

## Example Use Cases

* Customer support assistant
* Travel booking assistant
* Internal company knowledge assistant
* Policy and procedure assistant
* FAQ chatbot

---


