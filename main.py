"""Simple entry point for the RAG pipeline."""

from Chains.rag_chain import RAGChain
from config import get_env, logger


def main() -> None:
    """Run the pipeline with values from the environment."""
    source_path = get_env("RAG_SOURCE_PATH", "DocumentLoader/dummy_langchain_test.txt")
    query = get_env("RAG_QUERY", "Summarize the document in a concise way.")

    try:
        chain = RAGChain(source_path, query)
        result = chain.run()
        print("\n=== RAG Response ===")
        print(result)
    except Exception as exc:
        logger.exception("RAG pipeline failed: %s", exc)


if __name__ == "__main__":
    main()
