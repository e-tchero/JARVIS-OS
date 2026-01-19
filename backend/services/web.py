from duckduckgo_search import DDGS
from backend.core.connectivity import check_internet

def search_web(query, max_results=3):
    if not check_internet():
        return "Offline: Cannot search the web."
    
    try:
        results = DDGS().text(query, max_results=max_results)
        if not results:
            return "No results found."
        
        summary = ""
        for r in results:
            summary += f"- {r['title']}: {r['body']}\n"
        return summary
    except Exception as e:
        return f"Search Error: {e}"
