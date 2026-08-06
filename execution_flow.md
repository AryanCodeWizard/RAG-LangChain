# Execution Flow Diagram

```mermaid
sequenceDiagram
    participant User
    participant Main as main.py
    participant Chain as Chains/rag_chain.py
    participant Loader as DocumentLoader
    participant Splitter as TextSplitter
    participant Embed as Embeddings
    participant Store as VectorStores
    participant Retriever
    participant Model as Gemini Chat

    User->>Main: Run application
    Main->>Chain: Start RAG pipeline
    Chain->>Loader: Load source document
    Loader-->>Chain: Return LangChain Document
    Chain->>Splitter: Split into chunks
    Splitter-->>Chain: Return chunked documents
    Chain->>Embed: Create embeddings
    Embed-->>Chain: Return embedding vectors
    Chain->>Store: Build FAISS index
    Store-->>Chain: Persisted vector store
    Chain->>Retriever: Retrieve relevant chunks
    Retriever-->>Chain: Relevant context
    Chain->>Model: Generate answer
    Model-->>Chain: Final response
    Chain-->>Main: Return answer
    Main-->>User: Print answer
```
