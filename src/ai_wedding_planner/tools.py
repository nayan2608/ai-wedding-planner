
import logging
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain.tools import tool 

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s | %(levelname)s | %(message)s"
)

load_dotenv()

_client = TavilyClient()

@tool
def web_search(topic: str) -> str:
    """Search the web for a given topic and return the results."""

    logging.info(f"Searching the web for topic: {topic}")
    
    try:
        response = _client.search(topic)
        return response
    except Exception:
        logging.exception("Web search failed.")
        return "Web search failed. Please try again later."
