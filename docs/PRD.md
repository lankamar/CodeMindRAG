# Product Requirements Document (PRD): CodeMindRAG

## 1. Product Context
**Objective:** Provide an intelligent, scalable, and private Retrieval-Augmented Generation (RAG) system that allows developers to converse with the codebase and documentation of any GitHub repository. Originally conceptualized for XTTS and voice cloning, this tool is built generically to support any technical domain.

## 2. Target Audience
- Developers needing deep context on legacy or new codebases.
- Technical Writers and Project Managers.
- DevSecOps looking to verify architectural patterns based on code contents.

## 3. Key Features
1. **Repository Ingestion:** Ability to clone/download a GitHub repository and parse `.md`, `.py`, `.js`, etc.
2. **Intelligent Chunking:** Semantic splitting of long files to fit LLM window sizes while preserving context (overlap).
3. **Local Vector Storage:** Using ChromaDB to ensure no data leaves the local machine (or specific cloud instance) against the user's will.
4. **Local LLM Support:** Native Ollama integration to run Llama 3 or Mistral locally, guaranteeing 100% privacy and zero-cost operation.
5. **Interactive UI:** A simple frontend interface for end-users to search, query, and rate the LLM's responses.
6. **Feedback Loop:** Save user ratings (Useful / Not Useful) on generated responses to iteratively improve retriever performance.

## 4. Architecture
### Backend (Python/FastAPI)
- `rag_core/`: The core logic dealing with embeddings (HuggingFace), storage (ChromaDB), and generation (LangChain + Ollama).
- `api/`: REST APIs handling requests from the frontend or direct programmatic access.
- `indexer/`: Scripts tasked with fetching and preparing text data from external sources.

### Frontend (HTML/JS)
- A vanilla, lightweight UI connected to the backend.

### Deployment (Docker)
- Fully containerized. `docker-compose` can spin up the API and automatically handle networks.

## 5. Non-Functional Requirements
- **Privacy:** By default, no API keys are required for third-party cloud LLMs. Data does not leave the host machine.
- **Scalability (goal, not implemented):** the design aims to allow swapping ChromaDB or Ollama for other providers. Today `rag_core/llm_chain.py` only supports `ollama`; another provider needs code, not just `config.json`.
- **Performance:** Sub-second retrieval times using local FAISS/ChromaDB. Generation times depend strictly on the LLM host (GPU/CPU).
