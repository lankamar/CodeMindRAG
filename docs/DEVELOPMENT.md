# Developer Guide

Welcome to the internal workings of CodeMindRAG.

## Project Structure
```text
CodeMindRAG/
├── api/                   # FastAPI Server endpoints
├── docs/                  # Internal Documentation
├── frontend/              # Web UI
├── indexer/               # Scripts to fetch and prepare documents
├── rag_core/              # LangChain RAG pipeline
│   ├── chunker.py         # Text Splitters
│   ├── embedder.py        # HuggingFace Embeddings initialization
│   ├── retriever.py       # ChromaDB interactions
│   └── llm_chain.py       # Ollama integration and Prompts
├── rag_pipeline.py        # Main Orchestrator
├── tests/                 # Unit Tests (pytest)
└── config.json            # Central config file
```

## How It Works

1. **Indexing Flow (`indexer/`)**: 
   - A URL (GitHub repo) is provided.
   - Files are fetched (`.md`, `.py`, etc).
   - `rag_core/chunker.py` uses `RecursiveCharacterTextSplitter` to divide the code.
   - `rag_core/embedder.py` converts the text chunks to dense vectors using `all-MiniLM-L6-v2`.
   - `rag_core/retriever.py` saves them to `./chroma_db`.

2. **Querying Flow (`rag_pipeline.py`)**:
   - User provides a query: "How is routing handled?"
   - The query is embedded.
   - `retriever` finds the `top_k` (default 5) most similar chunks in ChromaDB.
   - `llm_chain` formats a strict prompt containing these chunks.
   - Ollama generates the markdown answer.

## Extending the Project
- **Adding a new LLM provider**: Edit `rag_core/llm_chain.py`. Check `config["llm"]["provider"]` and initialize a different LangChain chat model (e.g., `ChatOpenAI`).
- **Swapping VectorDB**: If migrating to Pinecone, update `rag_core/retriever.py` to use `Pinecone(index_name=...)` instead of `Chroma`.

## Testing
Run tests from the root directory:
```bash
pytest tests/
```
Ensure you have mocked external HTTP calls and LLM outputs where appropriate to keep tests fast.
