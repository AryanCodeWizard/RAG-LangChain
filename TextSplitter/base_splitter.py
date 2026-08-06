"""Simple text splitter example."""

from langchain_core.documents import Document
from langchain_text_splitters import CharacterTextSplitter

from config import logger

text = "This is a sample text for splitting into chunks. " * 3

doc = Document(page_content=text, metadata={"source": "sample"})

splitter = CharacterTextSplitter(chunk_size=50, chunk_overlap=0, separator="")
result = splitter.split_documents([doc])

logger.info("Split into %d chunks", len(result))
for index, chunk in enumerate(result[:3], start=1):
    print(f"Chunk {index}: {chunk.page_content}")
