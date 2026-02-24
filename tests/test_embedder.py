import pytest
from rag_core.embedder import get_embedder

def test_embedder_initialization():
    """Test that the embedder can be successfully initialized."""
    # This might download the model on the first run if not cached, 
    # but it verifies the initialization logic is sound.
    embedder = get_embedder()
    assert embedder is not None
    assert hasattr(embedder, "embed_query")
    
def test_embed_sample_text():
    embedder = get_embedder()
    embedding = embedder.embed_query("This is a test document.")
    assert isinstance(embedding, list)
    assert len(embedding) > 0
    # MiniLM-L6-v2 produces 384-dimensional embeddings
    assert len(embedding) == 384
