from langchain.tools import tool
from dotenv import load_dotenv
from tavily import TavilyClient
import logging

load_dotenv()

tavily_client = TavilyClient()


@tool
def search_web(topic: str) -> str:
    """Search the web for information on a given topic and return formatted results."""
    logging.info(f"Searching the web for information on {topic}")
    results = tavily_client.search(topic, max_results=5).get("results", [])
    if not results:
        return "No results found."
    return "\n\n".join(
        f"{r.get('title', '')}\n{r.get('url', '')}\n{r.get('content', '')}"
        for r in results
    )
