# 🧠 RAG From Scratch

A complete implementation of **Retrieval-Augmented Generation (RAG)** without using frameworks like LangChain or LlamaIndex.

The goal of this project is to understand every component of a RAG pipeline by building it from scratch using Python.

---

# Project Goal

Instead of relying on high-level frameworks, we will implement each building block ourselves.

By the end of this project, you'll understand:

- Document Loading
- Text Chunking
- Embeddings
- Vector Search
- Similarity Search
- FAISS Indexing
- Retrieval
- Prompt Engineering
- LLM Integration
- Complete RAG Pipeline

After completing this project, transitioning to LangChain or LlamaIndex will be much easier because you'll understand what these frameworks are doing under the hood.

---

# Tech Stack

- Python
- NumPy
- FAISS
- Sentence Transformers
- Ollama / OpenAI
- PyPDF
- BeautifulSoup
- Requests

---

# Project Architecture

```
                  Documents
                      │
                      ▼
             Document Loader
                      │
                      ▼
              Text Splitter
                      │
                      ▼
           Embedding Generator
                      │
                      ▼
              FAISS Vector Store
                      │
                      ▼
                 Retriever
                      │
                      ▼
             Prompt Construction
                      │
                      ▼
                     LLM
                      │
                      ▼
                   Response
```

---

# Folder Structure

```
src/
├── loaders/
├── splitter/
├── embeddings/
├── vectorstore/
├── retriever/
├── llm/
├── prompts/
├── pipeline/
└── utils/
```

Each module has a single responsibility.

---

# Learning Roadmap

## Phase 1 — Embeddings

### Goal

Understand how text becomes vectors.

### Libraries

- sentence-transformers
- NumPy

### Topics

- Embeddings
- Cosine Similarity
- Dot Product
- Euclidean Distance

Mini Project

Encode sentences and build a semantic search system.

---

## Phase 2 — Vector Store

### Goal

Build your own vector database.

### Libraries

- FAISS
- NumPy

Topics

- Vector Indexing
- Similarity Search
- Top-K Search

Mini Project

Create a FAISS index and retrieve the nearest documents.

---

## Phase 3 — Document Loaders

Support multiple document formats.

- TXT
- PDF
- DOCX
- Websites

Libraries

- PyPDF
- python-docx
- BeautifulSoup
- Requests

---

## Phase 4 — Text Splitter

Implement your own chunking logic.

Topics

- Fixed-size chunks
- Overlapping chunks
- Sentence chunking
- Token chunking

---

## Phase 5 — Embedding Pipeline

Convert chunks into embeddings.

Flow

```
Document

↓

Chunks

↓

Embeddings

↓

Vector Store
```

---

## Phase 6 — Retriever

Implement your own retriever.

Flow

```
Question

↓

Embedding

↓

Similarity Search

↓

Top K Documents
```

---

## Phase 7 — LLM Integration

Connect to

- Ollama
- OpenAI

Prompt Template

```
You are a helpful assistant.

Context:

{retrieved_context}

Question:

{question}

Answer:
```

---

## Phase 8 — Complete RAG Pipeline

```
Question

↓

Retriever

↓

Relevant Chunks

↓

Prompt

↓

LLM

↓

Final Answer
```

---

# Dependencies

```bash
pip install numpy
pip install faiss-cpu
pip install sentence-transformers
pip install scikit-learn
pip install pypdf
pip install python-docx
pip install beautifulsoup4
pip install requests
pip install ollama
```

or

```bash
pip install -r requirements.txt
```

---

# Milestones

- [ ] Build PDF Loader
- [ ] Build TXT Loader
- [ ] Build DOCX Loader
- [ ] Build Website Loader
- [ ] Build Text Splitter
- [ ] Generate Embeddings
- [ ] Store Embeddings
- [ ] Implement FAISS
- [ ] Build Retriever
- [ ] Prompt Builder
- [ ] Connect LLM
- [ ] Build Complete RAG Pipeline
- [ ] Evaluate Retrieval Quality
- [ ] Add Hybrid Search
- [ ] Add Re-ranking
- [ ] Learn LangChain
- [ ] Rebuild the project using LangChain

---

# Future Improvements

- Hybrid Search (BM25 + Dense Retrieval)
- Cross Encoder Re-ranking
- Multi-Query Retrieval
- Parent Document Retrieval
- Metadata Filtering
- Agentic RAG
- Streaming Responses
- REST API
- Web Interface
- Docker Deployment

---

# References

- FAISS Documentation
- Sentence Transformers
- Hugging Face
- Ollama
- OpenAI API

---

# Final Goal

By completing this project, you should be able to answer these questions confidently:

- How are embeddings generated?
- How does vector search work?
- Why is chunking important?
- How does retrieval improve LLM responses?
- How does FAISS find similar vectors?
- How is a RAG pipeline built from scratch?
- What abstractions do frameworks like LangChain provide?

Once you've mastered these concepts, you'll be ready to build production-grade RAG systems using LangChain or LangGraph with a solid understanding of the underlying mechanics.

Happy Learning!

---

# Final Goal

rag-from-scratch/
│
├── README.md
├── requirements.txt
├── .gitignore
|
├── data/
│   ├── raw/
│   ├── processed/
│   └── embeddings/
│
├── notebooks/
│   ├── 01_embeddings.ipynb
│   ├── 02_vector_search.ipynb
│   ├── 03_chunking.ipynb
│   └── 04_rag_pipeline.ipynb
│
├── src/
│   ├── __init__.py
│   │
│   ├── loaders/
│   │   ├── pdf_loader.py
│   │   ├── text_loader.py
│   │   ├── docx_loader.py
│   │   └── web_loader.py
│   │
│   ├── splitter/
│   │   └── text_splitter.py
│   │
│   ├── embeddings/
│   │   └── embedding_model.py
│   │
│   ├── vectorstore/
│   │   ├── faiss_store.py
│   │   └── similarity.py
│   │
│   ├── retriever/
│   │   └── retriever.py
│   │
│   ├── llm/
│   │   ├── ollama_client.py
│   │   └── openai_client.py
│   │
│   ├── prompts/
│   │   └── prompt_template.py
│   │
│   ├── pipeline/
│   │   └── rag_pipeline.py
│   │
│   └── utils/
│       ├── document.py
│       └── helpers.py
│
├── tests/
│   ├── test_loader.py
│   ├── test_splitter.py
│   ├── test_embeddings.py
│   ├── test_vectorstore.py
│   └── test_retriever.py
│
└── app.py