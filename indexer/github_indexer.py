import os
import requests
from langchain_core.documents import Document
from rag_pipeline import RAGPipeline

def fetch_github_repo_contents(owner, repo, branch="main", subpath=""):
    """
    Recursively fetches files from a GitHub repository using the GitHub API.
    For production, consider using `GitLoader` from LangChain, but this is lighter.
    """
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{subpath}?ref={branch}"
    headers = {}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
        
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print(f"Failed to fetch {url}: {response.status_code}")
        return []

    documents = []
    items = response.json()
    
    if not isinstance(items, list):
        items = [items] # In case of a single file

    for item in items:
        if item["type"] == "dir":
            # Recursively fetch directory contents
            documents.extend(fetch_github_repo_contents(owner, repo, branch, item["path"]))
        elif item["type"] == "file":
            # Only process specific technical file types to avoid massive binary files
            valid_extensions = ['.md', '.py', '.js', '.ts', '.html', '.css', '.json', '.txt']
            if any(item["name"].endswith(ext) for ext in valid_extensions):
                print(f"Fetching file: {item['path']}")
                file_resp = requests.get(item["download_url"], headers=headers)
                if file_resp.status_code == 200:
                    text_content = file_resp.text
                    doc = Document(
                        page_content=text_content,
                        metadata={"source": f"github.com/{owner}/{repo}/{item['path']}"}
                    )
                    documents.append(doc)
    return documents

def index_repository(repo_url: str):
    """
    Parses a GitHub URL, fetches contents, and indexes them using the RAGPipeline.
    Expected format: https://github.com/owner/repo
    """
    # Clean and parse URL
    parts = repo_url.rstrip('/').split('/')
    if len(parts) < 2:
        print("Invalid GitHub URL format.")
        return
        
    owner = parts[-2]
    repo = parts[-1]
    
    print(f"Starting to index {owner}/{repo}...")
    documents = fetch_github_repo_contents(owner, repo)
    
    if not documents:
        print("No documents found or failed to fetch.")
        return
        
    print(f"Fetched {len(documents)} valid text files. Passing to RAG pipeline...")
    pipeline = RAGPipeline()
    pipeline.index_documents(documents)
    print("Repository indexing successfully completed!")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        repo_url = sys.argv[1]
    else:
        # Fallback to the default from config
        import json
        with open("config.json") as f:
            config = json.load(f)
        repos = config.get("repositories_to_index", [])
        if repos:
            repo_url = f"https://github.com/{repos[0]}"
        else:
            print("Usage: python github_indexer.py <github_repo_url>")
            sys.exit(1)
            
    index_repository(repo_url)
