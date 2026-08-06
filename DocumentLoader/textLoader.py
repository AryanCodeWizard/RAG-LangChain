import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


load_dotenv()

# Initialize the modern low-latency Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.3
)

parser = StrOutputParser()

prompt = PromptTemplate(
    template='Summarize the key information found in this text:\n\n{document_content}',
    input_variables=['document_content']
)

try:
    with open('dummy_langchain_test.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Wrap the string content into LangChain's core Document primitive
    docs = [Document(page_content=content, metadata={'source': 'dummy_langchain_test.txt'})]
    
    
except FileNotFoundError:
    print("Error: dummy_langchain_test.txt was not found in your directory.")
    exit()



chain = prompt | model | parser 

response = chain.invoke({'document_content': docs[0].page_content})
print("\n--- Summary Response ---")
print(response)
