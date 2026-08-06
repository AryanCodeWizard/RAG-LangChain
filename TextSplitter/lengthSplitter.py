import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

load_dotenv()

# Use the same PDF path as the loader for consistency.
pdf_path = os.getenv("PDF_PATH", "/Users/aryanraj/Desktop/RAGApplication/DocumentLoader/abc.pdf")

# Load the PDF document.
loader = PyPDFLoader(pdf_path)
docs = loader.load()

# Create a simple length-based splitter.
splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator="",
)

result = splitter.split_documents(docs)

print(f"Total chunks: {len(result)}")
for index, chunk in enumerate(result[:3], start=1):
    print(f"\n--- Chunk {index} ---")
    print(chunk.page_content)
