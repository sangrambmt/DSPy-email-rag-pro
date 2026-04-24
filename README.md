# DSPy Email RAG Pro

A production-oriented Retrieval Augmented Generation system for emails and documents.

Documents placed in a folder are automatically:

* extracted
* chunked with metadata
* embedded
* indexed

Queries are answered using:

* hybrid retrieval (vector + keyword)
* reranking
* strict grounded prompting
* optional DSPy reasoning layer

---

# What Makes This Different

This is not a basic RAG implementation.

The system includes:

* Hybrid search (vector + BM25)
* Cross-encoder reranking
* Metadata-aware retrieval
* Query rewriting
* DSPy-based reasoning layer
* Async FastAPI backend
* Redis caching for low latency
* Freshness handling (auto re-index)
* Evaluation-ready structure

---

# Project Structure

```text
DSPy-email-rag-pro/

├── app/
│   ├── main.py
│   ├── config.py
│   ├── embed.py
│   ├── retrieve.py
│   ├── prompt.py
│   ├── llm.py
│   ├── chunk.py
│   ├── schemas.py
│   └── extractors.py
│
├── dspy_rag/
│   ├── config.py
│   ├── signatures.py
│   ├── modules.py
│   ├── pipeline.py
│   ├── retriever_adapter.py
│   ├── evaluator.py
│   └── examples.py
│
├── data/
│   ├── emails/
│   └── index/
│
├── logs/
├── test/
├── fetch_email.py
├── watcher.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Setup

## 1. Clone repository

```bash
git clone https://github.com/your-username/DSPy-email-rag-pro.git
cd DSPy-email-rag-pro
```

## 2. Create virtual environment

```bash
python -m venv venv
```

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

## 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Start Redis

```bash
redis-server
```

## 5. Configure environment

Create `.env` file:

```
OPENAI_API_KEY=sk-xxxx

EMBEDDING_MODEL=text-embedding-3-large
LLM_MODEL=gpt-4o-mini

RETRIEVAL_TOP_K=8
RERANK_TOP_K=3

CACHE_ENABLED=true
```

---

# Run System

## 1. Start indexer

```bash
python watcher.py
```

## 2. Start API

```bash
uvicorn app.main:app --reload
```

## 3. Ask questions

Open:

```
http://127.0.0.1:8000/docs
```

Example queries:

```
What is the pricing?
What is the deadline?
What issue was escalated?
```

---

# Supported File Types

| File Type    | Extension | Extraction  |
| ------------ | --------- | ----------- |
| Text         | .txt      | Native      |
| PDF          | .pdf      | pypdf       |
| Word         | .docx     | python-docx |
| PPT          | .pptx     | python-pptx |
| PPT (legacy) | .ppt      | Limited     |

Place files in:

```
data/emails/
```

---

# DSPy Mode

```bash
python -m dspy_rag.examples
```

---

# End-to-End Flow

```
Document → Extract → Chunk → Embed → Store

Query
→ Rewrite
→ Hybrid Search
→ Rerank
→ DSPy / Prompt
→ LLM

Output → Answer + Sources
```

---

# Features

## Retrieval

* Vector search
* BM25 search
* Hybrid ranking
* Reranking

## Generation

* OpenAI LLM
* Strict grounding
* Citation control

## Data

* Metadata chunks
* Filtering
* Auto refresh

## Performance

* Async API
* Redis cache

## Observability

* Logs
* Latency tracking

---

# Testing

```bash
python test/run_all_tests.py
```

---

# Optional Email Ingestion

```bash
python fetch_email.py
```

---

# Design Principles

* No hallucination
* Context-first answers
* Safe fallback: "I don't know based on the documents"
* Modular architecture

---

# Summary

| Layer     | Status     |
| --------- | ---------- |
| Retrieval | Advanced   |
| Reranking | Enabled    |
| Hybrid    | Enabled    |
| DSPy      | Integrated |
| Async     | Enabled    |
| Cache     | Enabled    |

---

# Future Improvements

* UI (Streamlit / Web)
* Evaluation tools
* Deployment
* Multi-tenant system