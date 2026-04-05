import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()
client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_web(query: str, max_results: int = 5) -> list[dict]:
    """
    Search the web for a given query.
    Returns list of {title, url, snippet} dicts.
    """
    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=max_results,
        include_answer=False
    )

    results = []
    for r in response.get("results", []):
        results.append({
            "title": r.get("title", ""),
            "url": r.get("url", ""),
            "snippet": r.get("content", "")
        })

    return results
