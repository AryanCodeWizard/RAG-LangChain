"""Simple embedding example."""

from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config import get_env, logger

api_key = get_env("GOOGLE_API_KEY")
model_name = get_env("EMBEDDING_MODEL", "gemini-embedding-001")

if api_key:
    embeddings = GoogleGenerativeAIEmbeddings(model=model_name, google_api_key=api_key)
    logger.info("Embedding model ready: %s", model_name)
else:
    logger.warning("GOOGLE_API_KEY not set; skipping embedding initialization")
