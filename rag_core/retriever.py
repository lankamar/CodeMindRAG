from langchain_community.vectorstores import Chroma
from rag_core.embedder import get_embedder
import json
import os

def get_vector_store():
    """
    Initializes and returns the Chroma vector database.
    """
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    persist_directory = config.get("vector_db", {}).get("directory", "./chroma_db")
    if not os.path.isabs(persist_directory):
        # Relativa a la raíz del proyecto, no a la carpeta desde donde se ejecuta.
        persist_directory = os.path.join(os.path.dirname(os.path.dirname(__file__)), persist_directory)
    embeddings = get_embedder()
    
    # Ensure directory exists
    os.makedirs(persist_directory, exist_ok=True)
    
    vector_store = Chroma(
        persist_directory=persist_directory, 
        embedding_function=embeddings
    )
    return vector_store

def get_retriever():
    """
    Returns a configured retriever from the vector store.
    """
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    top_k = config.get("search", {}).get("top_k", 5)
    
    store = get_vector_store()
    return store.as_retriever(search_kwargs={"k": top_k})
