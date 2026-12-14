"""Indexa una carpeta local: nada sale de la máquina (salvo la primera descarga del modelo de embeddings)."""
import os
import sys
from pathlib import Path

from langchain_core.documents import Document

from indexer.github_indexer import VALID_EXTENSIONS

IGNORAR = {".git", "node_modules", ".venv", "venv", "__pycache__", "chroma_db", "dist", "build"}
MAX_BYTES = 500_000


def leer_carpeta(carpeta: str) -> list[Document]:
    raiz = Path(carpeta).resolve()
    documentos = []
    for ruta in sorted(raiz.rglob("*")):
        if any(parte in IGNORAR for parte in ruta.relative_to(raiz).parts):
            continue
        if ruta.is_file() and ruta.suffix in VALID_EXTENSIONS and ruta.stat().st_size <= MAX_BYTES:
            try:
                texto = ruta.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            documentos.append(Document(page_content=texto, metadata={"source": f"{raiz.name}/{ruta.relative_to(raiz)}"}))
    return documentos


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print("Uso: python -m indexer.local_indexer <carpeta>")
        sys.exit(1)
    docs = leer_carpeta(sys.argv[1])
    print(f"{len(docs)} archivos de texto encontrados. Indexando...")
    from rag_pipeline import RAGPipeline
    RAGPipeline().index_documents(docs)
    print("Listo.")
