import os
from dotenv import load_dotenv  
from crewai.tools import tool
from tavily import TavilyClient

load_dotenv()

LEGAL_SOURCES = [
    "pakistanlawsite.com"
]

def _is_legal_source(url: str) -> bool:
    return any(source in url for source in LEGAL_SOURCES)

@tool("Legal Precedent Search Tool")
def search_legal_precedents(query: str) -> list[dict]:
    """
    Use Tavily Search to find precedent legal cases for a given legal issue.
    sample tool input: "Home trespassing and theft - precedent cases in India"

    Args:
        query (str): The structured legal issue or case summary.

    Returns:
        list[dict]: Relevant case titles, summaries, and links from trusted Pakistani legal sources.
    """
    
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    if not tavily_api_key:
        raise ValueError("TAVILY_API_KEY environment variable is not set.")
    
    client = TavilyClient(api_key=tavily_api_key)
    search_results = client.search(query, num_results=5)

    filtered_results = [
        {
            "title": result.title,
            "summary": result.summary,
            "url": result.url
        }
        for result in search_results
        if _is_legal_source(result.url)
    ]

    return filtered_results if filtered_results else [{
        "title": "No relevant legal precedents found",
        "summary": "No matching results found from trusted Indian legal sources.",
        "link": None
    }]