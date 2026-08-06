"""Simple loader example."""

from pathlib import Path

from langchain_core.documents import Document

from config import logger

file_path = "DocumentLoader/dummy_langchain_test.txt"
path = Path(file_path)

if not path.exists():
    raise FileNotFoundError(f"Source file not found: {file_path}")

text = path.read_text(encoding="utf-8")
doc = Document(page_content=text, metadata={"source": str(path)})

logger.info("Loaded document from %s", file_path)
print(doc.page_content)
