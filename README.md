# MCP RAG Assistant

A Retrieval-Augmented Generation (RAG) assistant that answers questions about the **Model Context Protocol (MCP)** using official MCP documentation.

The application crawls the official MCP documentation, creates embeddings, stores them in ChromaDB, retrieves the most relevant information for a user query, reranks the results using a Cross-Encoder model, and generates an answer with a local Ollama LLM.

---

## Features

* Crawl the official MCP documentation
* Automatically extract webpage text
* Split documents into semantic chunks
* Generate embeddings using Sentence Transformers
* Store embeddings in ChromaDB
* Perform semantic similarity search
* Improve retrieval quality using Cross-Encoder reranking
* Generate grounded answers with Ollama
* Display the documentation sources used to answer each question

---

## Project Structure

```text
mcp-rag-assistant/
│
├── app/
│   ├── embedding/
│   ├── ingestion/
│   ├── llm/
│   ├── pipeline/
│   ├── retrieval/
│   ├── config.py
│   └── main.py
│
├── data/
│
├── docs/
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python
* Ollama
* ChromaDB
* Sentence Transformers
* CrossEncoder Reranker
* BeautifulSoup
* Requests

---

## Installation

Clone the repository:

```bash
git clone https://github.com/ravikumar16661-sudo/mcp-rag-assistant.git
```

Move into the project folder:

```bash
cd mcp-rag-assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Build the Knowledge Base

Run:

```bash
python -m app.pipeline.build_knowledge_base
```

This will:

* Crawl the MCP documentation
* Create chunks
* Generate embeddings
* Store everything in ChromaDB

---

## Run the Assistant

```bash
python -m app.main
```

Example:

```
Ask a question:

What is MCP?

Answer:

MCP (Model Context Protocol) is an open protocol for connecting AI applications to external systems.

Sources:
https://modelcontextprotocol.io/
```

---

## Retrieval Pipeline

```
User Question
      │
      ▼
Embedding Model
      │
      ▼
Vector Search (ChromaDB)
      │
      ▼
Top Candidate Chunks
      │
      ▼
CrossEncoder Reranker
      │
      ▼
Best Chunks
      │
      ▼
Ollama
      │
      ▼
Final Answer
```

---

## Future Improvements

* Add MCP Server support
* Connect to Claude Desktop
* Stream LLM responses
* Support PDF ingestion
* Web interface with Streamlit
* Conversation memory
* Hybrid search (BM25 + Vector Search)

---

## Author

Ravi Kumar
