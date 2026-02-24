from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import json
import os

def get_chunker():
    """
    Returns a text splitter configured with parameters from config.json.
    """
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    chunk_config = config.get("chunking", {})
    chunk_size = chunk_config.get("chunk_size", 1000)
    chunk_overlap = chunk_config.get("chunk_overlap", 200)
    separators = chunk_config.get("separators", ["\n\n", "\n", " ", ""])
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=separators,
        length_function=len
    )
    return text_splitter

def chunk_documents(documents: list[Document]) -> list[Document]:
    """
    Splits a list of LangChain Documents into smaller chunks.
    """
    splitter = get_chunker()
    return splitter.split_documents(documents)
