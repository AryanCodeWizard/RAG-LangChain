#one of the mpat used 
#rescursive character text splitting ->> \n\n,\n,'-'," "->paragragh,sentence,word ,chars


from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader

loader =PyPDFLoader("/Users/aryanraj/Desktop/RAGApplication/DocumentLoader/abc.pdf") 
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=25,
    chunk_overlap=2,
)

chunks=splitter.split_documents(docs)
print(len(chunks))
print(chunks)
