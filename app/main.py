from fastapi import FastAPI, HTTPException, Request
from app.schemas import AskRequest, AskResponse
from app.retrieve import retrieve
from app.prompt import build_prompt
from app.llm import generate_answer
from app.config import settings
from app.cache import get_cached_answer, set_cached_answer

import time
import asyncio
from collections import defaultdict

app = FastAPI(title="Email RAG Pro")

_rate_limit_store = defaultdict(list)


def _check_rate_limit(client_ip: str):
    limit = settings.RATE_LIMIT_PER_MINUTE
    now = time.time()

    window = _rate_limit_store[client_ip]
    window = [t for t in window if now - t < 60]
    window.append(now)

    _rate_limit_store[client_ip] = window

    if len(window) > limit:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")


@app.post("/ask", response_model=AskResponse)
async def ask(req: AskRequest, request: Request):
    try:
        client_ip = request.client.host
        _check_rate_limit(client_ip)

        # --- Cache ---
        cached = get_cached_answer(req.question)
        if cached:
            return AskResponse(**cached)

        start_time = time.time()

        # --- Retrieval async ---
        chunks = await asyncio.to_thread(
            retrieve,
            req.question,
            req.top_k,
            req.file_filter
        )

        if not chunks:
            return AskResponse(
                answer="No relevant context found.",
                sources=[]
            )

        prompt = build_prompt(req.question, chunks)

        # --- LLM async ---
        answer = await asyncio.to_thread(generate_answer, prompt)

        sources = list({
            c["meta"].get("file_name") or c["meta"].get("file") or "unknown"
            for c in chunks
        })

        response = {
            "answer": answer,
            "sources": sources
        }

        # --- Store cache ---
        set_cached_answer(req.question, response)

        if settings.LOGGING_ENABLED:
            latency = round((time.time() - start_time) * 1000, 2)
            print({
                "query": req.question,
                "latency_ms": latency,
                "cached": False
            })

        return AskResponse(**response)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))