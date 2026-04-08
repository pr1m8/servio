"""Redis-backed cache service."""
from __future__ import annotations

import json
import random
import time
from collections.abc import Awaitable, Callable
from typing import Any

from servio.cache.models import CacheEnvelope


class CacheService:
    """JSON cache helper backed by Redis."""

    def __init__(self, redis_client: Any, *, namespace: str = "cache", version: str = "v1") -> None:
        self._redis = redis_client
        self._namespace = namespace
        self._version = version

    def key(self, logical_key: str) -> str:
        """Return a namespaced cache key."""
        return f"{self._namespace}:{self._version}:{logical_key}"

    async def get(self, logical_key: str) -> Any | None:
        """Return cached value if present."""
        raw = await self._redis.get(self.key(logical_key))
        if raw is None:
            return None
        payload = json.loads(raw)
        return payload["value"]

    async def set(self, logical_key: str, value: Any, ttl_seconds: int, *, jitter_ratio: float = 0.0) -> None:
        """Store a cached value with optional positive TTL jitter."""
        jitter = int(ttl_seconds * jitter_ratio)
        ttl = ttl_seconds + random.randint(0, jitter) if jitter > 0 else ttl_seconds
        envelope = CacheEnvelope(
            value=value,
            cached_at_epoch_ms=int(time.time() * 1000),
            ttl_seconds=ttl,
        )
        payload = {
            "value": envelope.value,
            "cached_at_epoch_ms": envelope.cached_at_epoch_ms,
            "ttl_seconds": envelope.ttl_seconds,
        }
        await self._redis.setex(self.key(logical_key), ttl, json.dumps(payload))

    async def delete(self, logical_key: str) -> None:
        """Delete a logical cache key."""
        await self._redis.delete(self.key(logical_key))

    async def get_or_set(
        self,
        logical_key: str,
        ttl_seconds: int,
        producer: Callable[[], Awaitable[Any]],
        *,
        jitter_ratio: float = 0.0,
    ) -> Any:
        """Get cached value or compute/store it."""
        cached = await self.get(logical_key)
        if cached is not None:
            return cached
        value = await producer()
        await self.set(logical_key, value, ttl_seconds, jitter_ratio=jitter_ratio)
        return value
