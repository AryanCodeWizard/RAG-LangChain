"""Simple text file loader."""

from pathlib import Path

from langchain_core.documents import Document

from config import logger

path = Path("DocumentLoader/dummy_langchain_test.txt")

if not path.exists():
    raise FileNotFoundError(f"Source file not found: {path}")

text = path.read_text(encoding="utf-8")
doc = Document(page_content=text, metadata={"source": str(path)})

logger.info("Loaded text file from %s", path)
print(doc.page_content)
