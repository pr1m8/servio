"""Redis-backed idempotency service."""
from __future__ import annotations

import hashlib
import json
from typing import Any


class IdempotencyService:
    """Store and replay idempotent request results."""

    def __init__(self, redis_client: Any, *, namespace: str = "idempotency") -> None:
        self._redis = redis_client
        self._namespace = namespace

    def fingerprint(self, method: str, path: str, query: str, body: bytes) -> str:
        """Return a request fingerprint."""
        digest = hashlib.sha256()
        digest.update(method.encode())
        digest.update(path.encode())
        digest.update(query.encode())
        digest.update(body)
        return digest.hexdigest()

    async def get(self, key: str) -> Any | None:
        """Return an idempotent replay payload if present."""
        raw = await self._redis.get(f"{self._namespace}:{key}")
        return None if raw is None else json.loads(raw)

    async def set(self, key: str, value: Any, ttl_seconds: int) -> None:
        """Store an idempotent replay payload."""
        await self._redis.setex(f"{self._namespace}:{key}", ttl_seconds, json.dumps(value))
