import os
from dotenv import load_dotenv
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

load_dotenv()

csv_path = "data.csv"


if not os.path.exists(csv_path):
    print(f"Error: Target CSV file not found at path: {csv_path}")
    exit()


loader = CSVLoader(
    file_path=csv_path,
    csv_args={
        'delimiter': ',',
        'quotechar': '"'
    }
)


csv_docs = loader.lazy_load()


model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)
parser = StrOutputParser()

prompt = PromptTemplate(
    template="Analyze the following record entry from our database and summarize its content:\n\n{row_content}",
    input_variables=["row_content"]
)

chain = prompt | model | parser

print("\n--- Processing Tabular CSV Data ---")
for idx, row_doc in enumerate(csv_docs, start=1):
    print(f"\n--- Row Record {idx} Metadata: {row_doc.metadata} ---")
    print(f"Raw Entry Content:\n{row_doc.page_content}")
    
    # Execute text extraction on the individual document segment
    response = chain.invoke({"row_content": row_doc.page_content})
    print(f"AI Analysis:\n{response}")
    
    # Optional constraint: Break early to test structure configurations
    if idx >= 3:
        print("\n[Preview Complete] Stopping after 3 rows.")
        break
