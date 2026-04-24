import time
from typing import List, Dict
from app.embed import get_collection
from app.config import settings

# --- Reranker ---
from sentence_transformers import CrossEncoder
_reranker = CrossEncoder(settings.RERANK_MODEL)

# --- Simple BM25 ---
from rank_bm25 import BM25Okapi


def _tokenize(text: str):
    return text.lower().split()


def _build_bm25(docs: List[str]):
    tokenized = [_tokenize(d) for d in docs]
    return BM25Okapi(tokenized)


def _hybrid_score(vector_scores, bm25_scores):
    alpha = settings.HYBRID_ALPHA
    combined = []
    for v, b in zip(vector_scores, bm25_scores):
        combined.append(alpha * v + (1 - alpha) * b)
    return combined


def _rewrite_query(query: str) -> str:
    if not settings.QUERY_REWRITE_ENABLED:
        return query

    # simple heuristic rewrite (cheap, no extra API call)
    if len(query.split()) <= 3:
        return f"{query} in email or contract details"
    return query


def _filter_by_threshold(docs, scores):
    filtered = []
    for d, s in zip(docs, scores):
        if s >= settings.SIMILARITY_THRESHOLD:
            filtered.append((d, s))
    return filtered


def retrieve(query: str, top_k: int = 5, file_filter: str | None = None) -> List[Dict]:
    start_time = time.time()

    collection = get_collection()

    # --- Rewrite query ---
    query = _rewrite_query(query)

    where = None
    if file_filter:
        where = {"file_name": file_filter}

    # --- Vector search ---
    results = collection.query(
        query_texts=[query],
        n_results=max(top_k, settings.RETRIEVAL_TOP_K),
        where=where
    )

    docs = results["documents"][0]
    metas = results["metadatas"][0]
    distances = results["distances"][0]

    # Convert distance → similarity
    vector_scores = [1 - d for d in distances]

    # --- BM25 ---
    bm25 = _build_bm25(docs)
    bm25_scores = bm25.get_scores(_tokenize(query))

    # --- Hybrid scoring ---
    hybrid_scores = _hybrid_score(vector_scores, bm25_scores)

    # --- Threshold filtering ---
    filtered = _filter_by_threshold(docs, hybrid_scores)

    if not filtered:
        return []

    filtered_docs, filtered_scores = zip(*filtered)

    # --- Reranking ---
    pairs = [(query, d) for d in filtered_docs]
    rerank_scores = _reranker.predict(pairs)

    ranked = sorted(
        zip(filtered_docs, metas, rerank_scores),
        key=lambda x: x[2],
        reverse=True
    )

    top = ranked[:settings.RERANK_TOP_K]

    # --- Build response ---
    response = []
    for doc, meta, score in top:
        response.append({
            "text": doc,
            "meta": meta,
            "score": float(score)
        })

    # --- Logging ---
    if settings.LOGGING_ENABLED:
        latency = round((time.time() - start_time) * 1000, 2)
        print({
            "query": query,
            "retrieved": len(docs),
            "after_filter": len(filtered_docs),
            "returned": len(response),
            "latency_ms": latency
        })

    return response