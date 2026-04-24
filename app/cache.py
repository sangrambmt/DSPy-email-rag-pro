import json
import hashlib
import redis
from app.config import settings

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)


def _make_key(prefix: str, data: str) -> str:
    return f"{prefix}:{hashlib.md5(data.encode()).hexdigest()}"


def get_cached_answer(query: str):
    if not settings.CACHE_ENABLED:
        return None

    key = _make_key("query", query)
    value = redis_client.get(key)

    if value:
        return json.loads(value)

    return None


def set_cached_answer(query: str, response: dict):
    if not settings.CACHE_ENABLED:
        return

    key = _make_key("query", query)
    redis_client.setex(key, 3600, json.dumps(response))