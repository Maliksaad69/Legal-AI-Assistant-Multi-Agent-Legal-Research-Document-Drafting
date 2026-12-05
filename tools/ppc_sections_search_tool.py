from crewai.tools import tool
from dotenv import load_dotenv
import os
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

@tool("PPC Sections Search Tool")
def search_ppc_sections(query:str) -> list[dict]:
    """
    Search PPC vector database for sections relevant to the input query.

    Args:
        query (str): User query in natural language.

    Returns:
        list[dict]: List of matching IPC sections with metadata and content.
    """
    load_dotenv()
    persist_dir = os.getenv("PERSIST_DIR")
    if not  persist_dir:
        raise ValueError("PERSIST_DIR environment variable is not set.")
    
    persist_dir_path = os.getenv("PERSIST_DIR")
    collection_name = os.getenv("PPC_COLLECTION_NAME")
    top_k = 3
    embedding_function = HuggingFaceEmbeddings()
    vector_db = Chroma(
        collection_name=collection_name,
        persist_directory=persist_dir_path,
        embedding_function=embedding_function
    )
    docs = vector_db.similarity_search(query, k=top_k)
    
    return [
        {
            "section": doc.metadata.get("section"),
            "section_title": doc.metadata.get("section_title"),
            "chapter": doc.metadata.get("chapter"),
            "chapter_title": doc.metadata.get("chapter_title"),
            "content": doc.page_content
        }
        for doc in docs
    ]