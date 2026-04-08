"""Redis-backed rate limiting primitives."""
from __future__ import annotations

import time
from typing import Any


class RateLimitService:
    """Provide fixed-window and sliding-window rate limiting."""

    def __init__(self, redis_client: Any, *, namespace: str = "ratelimit") -> None:
        self._redis = redis_client
        self._namespace = namespace

    async def fixed_window(self, key: str, *, limit: int, window_seconds: int) -> tuple[bool, int]:
        """Apply a fixed-window rate limit."""
        bucket = int(time.time()) // window_seconds
        full_key = f"{self._namespace}:fw:{key}:{bucket}"
        count = await self._redis.incr(full_key)
        if count == 1:
            await self._redis.expire(full_key, window_seconds)
        return count <= limit, count

    async def sliding_window(self, key: str, *, limit: int, window_seconds: int) -> tuple[bool, int]:
        """Apply a sliding-window rate limit using a sorted set."""
        now = time.time()
        full_key = f"{self._namespace}:sw:{key}"
        member = f"{now:.6f}"
        await self._redis.zadd(full_key, {member: now})
        await self._redis.zremrangebyscore(full_key, 0, now - window_seconds)
        count = await self._redis.zcard(full_key)
        await self._redis.expire(full_key, window_seconds)
        return count <= limit, count
