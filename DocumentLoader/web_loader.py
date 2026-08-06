import os
from dotenv import load_dotenv
from langchain_community.document_loaders import AsyncHtmlLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

urls = ["https://example.com"]

print(f"Starting asynchronous download for: {urls}")
loader = AsyncHtmlLoader(urls)
web_docs = loader.load()

if not web_docs:
    print("Error: No documents could be retrieved from the target URLs.")
    exit()

# Initialize low-latency pipeline
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)
parser = StrOutputParser()

prompt = PromptTemplate(
    template="Summarize the core structural content found on this web page:\n\n{web_content}",
    input_variables=["web_content"]
)

chain = prompt | model | parser

# Extract first page content safely
response = chain.invoke({"web_content": web_docs[0].page_content})

print("\n--- Web Content Summary Response ---")
print(response)
