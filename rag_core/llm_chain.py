from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from rag_core.retriever import get_retriever
import json
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    """
    Initializes the LLM. Defaults to Ollama, but can be extended to OpenAI.
    """
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
    with open(config_path, 'r') as f:
        config = json.load(f)
        
    provider = config.get("llm", {}).get("provider", "ollama")
    model_name = config.get("llm", {}).get("model_name", "llama3")
    temperature = config.get("llm", {}).get("temperature", 0.1)
    
    if provider == "ollama":
        base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
        llm = Ollama(model=model_name, base_url=base_url, temperature=temperature)
        return llm
    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")

def get_qa_chain():
    """
    Constructs the RetrievalQA chain combining the retriever and the LLM.
    """
    llm = get_llm()
    retriever = get_retriever()
    
    prompt_template = """Use the following pieces of context to answer the user's question.
If you don't know the answer based on the context, just say that you don't know, don't try to make up an answer.
Keep the answer technical and relevant to the codebase.

Context:
{context}

Question:
{question}

Answer:"""
    
    PROMPT = PromptTemplate(
        template=prompt_template, input_variables=["context", "question"]
    )
    
    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": PROMPT}
    )
    return chain
