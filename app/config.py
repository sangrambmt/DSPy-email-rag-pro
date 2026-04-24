import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-large")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

    # Paths
    EMAIL_DIR = os.getenv("EMAIL_DIR", "data/emails")
    INDEX_DIR = os.getenv("INDEX_DIR", "data/index")
    CHROMA_DIR = os.getenv("CHROMA_DIR", "data/index/chroma")
    STATE_FILE = os.getenv("STATE_FILE", "data/index/indexed.json")
    LOG_FILE = os.getenv("LOG_FILE", "logs/rag.log")

    # Retrieval
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "emails")
    RETRIEVAL_TOP_K = int(os.getenv("RETRIEVAL_TOP_K", 8))
    RERANK_TOP_K = int(os.getenv("RERANK_TOP_K", 3))
    SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.30))

    # Hybrid search
    HYBRID_ALPHA = float(os.getenv("HYBRID_ALPHA", 0.60))
    BM25_TOP_K = int(os.getenv("BM25_TOP_K", 8))

    # Reranker
    RERANK_MODEL = os.getenv(
        "RERANK_MODEL",
        "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )

    # Generation
    TEMPERATURE = float(os.getenv("TEMPERATURE", 0.2))
    TOP_P = float(os.getenv("TOP_P", 0.9))
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", 500))

    # Query rewriting
    QUERY_REWRITE_ENABLED = os.getenv(
        "QUERY_REWRITE_ENABLED",
        "true"
    ).lower() == "true"

    # Caching
    CACHE_ENABLED = os.getenv("CACHE_ENABLED", "true").lower() == "true"
    CACHE_DIR = os.getenv("CACHE_DIR", "data/index/cache")

    # DSPy
    DSPY_ENABLED = os.getenv("DSPY_ENABLED", "true").lower() == "true"

    # API
    API_KEY = os.getenv("API_KEY")
    RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", 60))

    # Logging
    LOGGING_ENABLED = os.getenv("LOGGING_ENABLED", "true").lower() == "true"

    def __init__(self):
        if not self.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is required")


settings = Settings()