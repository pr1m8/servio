"""Redis client helpers."""
from __future__ import annotations

from typing import Any


def create_redis_client(redis_url: str) -> Any:
    """Create a shared Redis client."""
    try:
        import redis.asyncio as redis
        return redis.from_url(redis_url, decode_responses=True)
    except Exception as exc:
        raise RuntimeError("Redis extras are not installed.") from exc
