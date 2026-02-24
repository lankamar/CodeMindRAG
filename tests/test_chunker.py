import pytest
from langchain_core.documents import Document
from rag_core.chunker import get_chunker, chunk_documents

def test_chunker_initialization():
    chunker = get_chunker()
    assert chunker is not None
    # Verify default config or config loaded from config.json
    assert chunker._chunk_size > 0
    
def test_chunk_splitting():
    # Create a long fake document
    long_text = "Word " * 500  # Should be easily over 1000 characters
    docs = [Document(page_content=long_text, metadata={"source": "test"})]
    
    chunks = chunk_documents(docs)
    
    # It should split into multiple chunks
    assert len(chunks) > 1
    
    # Each chunk should have the metadata
    for chunk in chunks:
        assert chunk.metadata["source"] == "test"
        assert len(chunk.page_content) <= 1000  # based on default config
