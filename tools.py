from langchain_core.tools import tool
from ddgs import DDGS
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from datetime import datetime

@tool
def search_tool(query: str) -> str:
    """Search the web for information."""
    results = DDGS().text(query, max_results=5)

    return "\n".join(
        f"{r['title']} - {r['href']}"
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



#NE MARCHAIT PAS LE 24 JUIN 2026
#wikipedia_api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=1000)
#wikipedia_tool = WikipediaQueryRun(api_wrapper=wikipedia_api_wrapper)

