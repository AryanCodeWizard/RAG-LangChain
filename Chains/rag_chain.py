"""Simple RAG chain example."""

from DocumentLoader.loader_factory import load_document
from Prompts.rag_prompt import prompt_text
from TextSplitter.base_splitter import result
from config import logger

source_path = "DocumentLoader/dummy_langchain_test.txt"
query = "Summarize the document"

try:
    documents = load_document(source_path)
    logger.info("Loaded %d document(s)", len(documents))
    print(prompt_text(query, documents[0].page_content))
    print(result)
except Exception as exc:
    logger.exception("RAG chain failed: %s", exc)
