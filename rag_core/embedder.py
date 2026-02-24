from langchain_community.embeddings import HuggingFaceEmbeddings
import json
import os

def get_embedder():
    """
    Initializes and returns the embedding model specified in config.json.
    By default, uses a fast, local HuggingFace model.
    """
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    model_name = config.get("vector_db", {}).get("embedding_model", "all-MiniLM-L6-v2")
    
    # Using HuggingFace Embeddings directly (downloads locally on first run)
    embeddings = HuggingFaceEmbeddings(model_name=model_name)
    return embeddings
