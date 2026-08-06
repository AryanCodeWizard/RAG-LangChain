"""Simple configuration and logging for the RAG application."""

import logging
import os

from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO").upper(), logging.INFO),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger("rag_app")


def get_env(key: str, default: str | None = None) -> str | None:
    """Return an environment variable value."""
    return os.getenv(key, default)
