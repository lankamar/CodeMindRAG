# CodeMindRAG

Hacé preguntas sobre tu propio código y tu documentación, y obtené respuestas con las fuentes citadas, **usando un modelo que corre en tu máquina** (Ollama). Es un sistema RAG (*Retrieval-Augmented Generation*) armado con LangChain, ChromaDB y FastAPI.

## El problema

Preguntarle a un asistente en la nube sobre código propio implica enviarle ese código. CodeMindRAG indexa los archivos en una base vectorial local y responde con un modelo local, así que **las consultas y el código indexado no salen de la máquina**.

## Cómo funciona

1. **Indexar.**
   - `indexer/local_indexer.py` lee una carpeta de tu disco: archivos `.py`, `.js`, `.ts`, `.md`, `.html`, `.css`, `.json` y `.txt`, ignorando `.git`, `node_modules` y similares.
   - `indexer/github_indexer.py` baja los archivos de un repositorio de GitHub mediante la API de GitHub.
2. **Trocear y vectorizar.** Los textos se dividen en fragmentos de 1000 caracteres y se convierten en vectores con `all-MiniLM-L6-v2` (sentence-transformers), que se guardan en ChromaDB (`chroma_db/`).
3. **Responder.** La API (`POST /search`) busca los 5 fragmentos más parecidos y se los pasa a Ollama (`llama3` por defecto) para que redacte la respuesta con sus fuentes. Si Ollama no está disponible, devuelve solo los fragmentos encontrados.
4. **Interfaz.** La API sirve una página web en `http://localhost:8000/` para hacer las preguntas.

## Qué sale a internet y qué no

| Momento | ¿Sale a internet? |
|---|---|
| Indexar una carpeta local | No |
| Indexar un repo de GitHub | Sí: descarga los archivos desde GitHub |
| Primera ejecución | Sí: descarga una vez el modelo de embeddings (Hugging Face) y el modelo de Ollama |
| Consultas | No: el modelo y la base corren en tu máquina |

No usa claves de OpenAI, Gemini ni Anthropic.

## Uso rápido

```bash
cp .env.example .env
docker-compose up -d --build
docker exec codemindrag_ollama ollama pull llama3
docker exec codemindrag_api python -m indexer.local_indexer /app   # o una carpeta montada
```

Después abrí http://localhost:8000/. Sin Docker, los pasos están en `SETUP.md`.

## Estado y límites

- **Solo Ollama.** Otro proveedor de modelos requiere programarlo en `rag_core/llm_chain.py`; no alcanza con cambiar `config.json`.
- **La interfaz solo consulta.** Indexar se hace desde la línea de comandos.
- **Las valoraciones** («¿te sirvió?») solo se registran en la consola del servidor: no se guardan ni mejoran la búsqueda.
- `max_tokens` y `similarity_threshold` de `config.json` todavía no se aplican.
- Las pruebas automáticas cubren el troceado, los embeddings, el indexador local y la API (salud, interfaz y CORS). No prueban una respuesta completa de Ollama.
- `docs/PRD.md` describe los objetivos del proyecto; no todos están implementados.

## Historial

- **1.1 (13/12/2026):**
  - Con Docker, la API ahora encuentra a Ollama (antes apuntaba a `localhost` dentro del contenedor).
  - El chequeo de salud de Ollama no usa `curl`, que la imagen no trae, y por eso la API no arrancaba.
  - La API sirve la interfaz web.
  - Se agregó el indexador de carpetas locales.
  - CORS acepta solo páginas abiertas en la misma máquina, y la interfaz escapa los fragmentos antes de mostrarlos.
  - El indexador de GitHub usa la rama por defecto y corta las descargas que tardan demasiado.
  - Se reescribió el CI, que nunca había corrido, y el README dice lo que el código hace.
- **1.0 (02/2026):** primera versión.

---

*Investigación de Marcelo, basada en evidencia y a la espera de la revisión de sus pares.*
