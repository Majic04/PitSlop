from langchain_core.tools import tool
from ddgs import DDGS
from datetime import datetime

@tool
def search_tool(query: str) -> str:
    """Search the web for information."""
    try:
        results = DDGS().text(query, max_results=5)
    except Exception as e:
        return f"Search failed ({e}). Try a different query or answer without web search."

    return "\n".join(
        f"{r['title']} - {r['href']}: {r.get('body', '')}"
        for r in results
    )

from langchain_core.tools import tool

@tool
def save_to_txt(data: str) -> str:
    """Saves the research output to a text file."""
    with open("research_output.txt", "w", encoding="utf-8") as f:
        f.write(data)
    return "Saved to research_output.txt"

tools = [search_tool, save_to_txt]
