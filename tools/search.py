from langchain_core.tools import tool
import wikipedia

@tool
def web_search(query: str) -> str:
    """Search Wikipedia for information about a topic."""
    try:
        results = wikipedia.search(query, results=3)
        summaries = []
        for title in results[:2]:
            try:
                summary = wikipedia.summary(title, sentences=3)
                summaries.append(f"{title}\n{summary}")
            except:
                continue
        return "\n---\n".join(summaries)
    except Exception as e:
        return f"Search error: {str(e)}"
