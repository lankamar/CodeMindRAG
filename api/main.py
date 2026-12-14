from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from rag_pipeline import RAGPipeline

app = FastAPI(title="CodeMindRAG API", version="1.0.0")

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    # Solo páginas abiertas en esta misma máquina (por ejemplo, frontend/index.html servido aparte).
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# Initialize RAG Pipeline globally
try:
    pipeline = RAGPipeline()
except Exception as e:
    print(f"Error initializing pipeline: {e}")
    pipeline = None

class QueryRequest(BaseModel):
    query: str

class FeedbackRequest(BaseModel):
    query: str
    response: str
    is_useful: bool

@app.get("/health")
def health_check():
    return {"status": "ok", "pipeline_loaded": pipeline is not None}

@app.post("/search")
def search(req: QueryRequest):
    if not pipeline:
        raise HTTPException(status_code=500, detail="RAG Pipeline is not initialized.")
    try:
        res = pipeline.query(req.query)
        # Format sources for frontend
        sources = []
        if "source_documents" in res:
            sources = [
                {"source": doc.metadata.get("source", "Unknown"), "content": doc.page_content[:200] + "..."}
                for doc in res["source_documents"]
            ]
        
        return {
            "answer": res.get("result", ""),
            "sources": sources
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/feedback")
def feedback(req: FeedbackRequest):
    # Por ahora solo se registra en la consola del servidor; no se guarda ni ajusta nada.
    print(f"Feedback received: {req.is_useful} for query: {req.query}")
    return {"status": "Feedback logged to console"}


# La interfaz web se sirve desde la misma API: http://localhost:8000/
FRONTEND = Path(__file__).resolve().parents[1] / "frontend"
app.mount("/ui", StaticFiles(directory=FRONTEND, html=True), name="ui")


@app.get("/", include_in_schema=False)
def raiz():
    return RedirectResponse("/ui/")
