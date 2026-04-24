import chromadb
from chromadb.utils import embedding_functions
from app.config import settings

# --- Chroma client ---
_client = chromadb.PersistentClient(path=settings.CHROMA_DIR)

# --- Embedding function ---
_embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
    api_key=settings.OPENAI_API_KEY,
    model_name=settings.EMBEDDING_MODEL
)

# --- Collection ---
_collection = _client.get_or_create_collection(
    name=settings.COLLECTION_NAME,
    embedding_function=_embedding_fn
)


def get_collection():
    return _collection


# --- Add chunks with metadata ---
def add_chunks(chunks: list):
    """
    chunks = [
        {
            "id": str,
            "text": str,
            "metadata": dict
        }
    ]
    """
    if not chunks:
        return

    ids = [c["id"] for c in chunks]
    documents = [c["text"] for c in chunks]
    metadatas = [c["metadata"] for c in chunks]

    _collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas
    )


# --- Delete by file (for freshness updates) ---
def delete_by_file(file_name: str):
    """
    Removes all chunks belonging to a file.
    Enables re-indexing / freshness.
    """
    if not file_name:
        return

    _collection.delete(
        where={"file_name": file_name}
    )