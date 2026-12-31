

from dotenv import load_dotenv
from functools import lru_cache
from langchain.chat_models import init_chat_model

load_dotenv()


@lru_cache(maxsize=1)
def get_gemini_model():
    """Initialize and return the Gemini chat model."""
    return init_chat_model(
        model="google_genai:gemini-3.5-flash-lite"
    )