import uuid
from datetime import datetime
from typing import List, Dict


def chunk_text(
    text: str,
    max_chars: int = 1000,
    overlap: int = 200,
    file_name: str = None,
    source: str = "file"
) -> List[Dict]:
    """
    Splits text into overlapping chunks with metadata.
    Returns structured chunks for better retrieval.
    """

    if not text or not text.strip():
        return []

    doc_id = str(uuid.uuid4())
    timestamp = datetime.utcnow().isoformat()

    chunks = []
    start = 0
    length = len(text)
    chunk_index = 0

    while start < length:
        end = min(start + max_chars, length)

        chunk = text[start:end].strip()

        # Skip noise
        if len(chunk) > 30:
            chunks.append({
                "id": f"{doc_id}_{chunk_index}",
                "text": chunk,
                "metadata": {
                    "doc_id": doc_id,
                    "file_name": file_name or "unknown",
                    "source": source,
                    "chunk_index": chunk_index,
                    "start_char": start,
                    "end_char": end,
                    "created_at": timestamp,
                    "updated_at": timestamp
                }
            })

            chunk_index += 1

        start = start + max_chars - overlap

        if start >= length:
            break

    return chunks