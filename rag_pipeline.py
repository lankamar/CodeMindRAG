from rag_core.retriever import get_vector_store
from rag_core.chunker import chunk_documents
from rag_core.llm_chain import get_qa_chain

class RAGPipeline:
    def __init__(self):
        self.vector_store = get_vector_store()
        try:
            self.qa_chain = get_qa_chain()
        except Exception as e:
            print(f"Warning: Could not initialize QA chain. {e}")
            self.qa_chain = None

    def index_documents(self, documents):
        """
        Chunks and indexes a list of raw documents into ChromaDB.
        """
        print(f"Dividing {len(documents)} documents into chunks...")
        chunks = chunk_documents(documents)
        print(f"Generated {len(chunks)} chunks. Indexing into vector store...")
        self.vector_store.add_documents(chunks)
        # Chroma >= 0.4 persiste solo; persist() quedó para versiones viejas.
        if hasattr(self.vector_store, "persist"):
            try:
                self.vector_store.persist()
            except Exception:
                pass
        print("Indexing complete.")
        return len(chunks)

    def query(self, question: str):
        """
        Queries the RAG system and returns the generated answer and source chunks.
        """
        if not self.qa_chain:
            # Fallback if LLM is not available, just do a semantic search
            print("LLM not available, performing semantic search only.")
            retriever = self.vector_store.as_retriever(search_kwargs={"k": 5})
            docs = retriever.invoke(question)
            return {
                "result": "LLM is not configured. Here are the most relevant snippets found:",
                "source_documents": docs
            }
            
        return self.qa_chain.invoke({"query": question})

if __name__ == "__main__":
    # Simple CLI test
    pipeline = RAGPipeline()
    res = pipeline.query("How does the embedding work?")
    print(res["result"])
