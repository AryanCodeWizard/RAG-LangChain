import os

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader

load_dotenv()

# Use an environment variable with a fallback to the sample PDF file.
pdf_path = os.getenv("PDF_PATH", "/Users/aryanraj/Desktop/RAGApplication/DocumentLoader/abc.pdf")

# Load the PDF document.
loader = PyPDFLoader(pdf_path)
docs = loader.load()

# Print the first page content.
if docs:
    print(docs[0].page_content)
else:
    print("No content found in the PDF.")
