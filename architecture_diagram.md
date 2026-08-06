# Architecture Diagram

```mermaid
flowchart TD
    A[User Query] --> B[RAG Chain]
    B --> C[DocumentLoader]
    C --> D[TextSplitter]
    D --> E[Embeddings]
    E --> F[VectorStores]
    F --> G[Retriever]
    G --> H[Prompts]
    H --> I[Models]
    I --> J[Final Answer]
```
