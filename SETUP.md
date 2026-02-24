# CodeMindRAG Setup Guide

Welcome to CodeMindRAG! Follow these steps to get your local environment running.

## Prerequisites
1. **Python 3.10+**
2. **Docker** and **Docker Compose** (Optional, but highly recommended)
3. **Ollama**: If you want to use local models, [download Ollama](https://ollama.ai/) and install it on your machine.
   - Run `ollama run llama3` to download the default model we will use.

## Local Installation (Without Docker)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lankamar/CodeMindRAG.git
   cd CodeMindRAG
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   ```bash
   cp .env.example .env
   # Edit .env with any tokens if necessary. No keys are required for local operation.
   ```

5. **Run the API server:**
   ```bash
   uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
   ```
   *The API will be available at `http://localhost:8000`*

## Docker Installation (Recommended)

Just run the quick-start script or use docker-compose:
```bash
docker-compose up --build
```
This will spin up both the FastAPI application and the frontend.

## Usage
Once the server is running:
1. Open `frontend/index.html` in your browser (or host it).
2. Use the UI to enter a GitHub repository URL to index it.
3. Start asking questions!
