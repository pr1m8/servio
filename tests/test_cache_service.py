"""Cache service tests."""
from __future__ import annotations

from typing import Any

import pytest

from servio.cache.service import CacheService


class FakeRedis:
    def __init__(self) -> None:
        self.store: dict[str, str] = {}

    async def get(self, key: str) -> str | None:
        return self.store.get(key)

    async def setex(self, key: str, ttl: int, value: str) -> None:
        self.store[key] = value

    async def delete(self, key: str) -> None:
        self.store.pop(key, None)


@pytest.mark.asyncio
async def test_get_or_set_round_trip() -> None:
    redis = FakeRedis()
    cache = CacheService(redis)

    calls = 0

    async def producer() -> Any:
        nonlocal calls
        calls += 1
        return {"ok": True}

    value1 = await cache.get_or_set("demo", 60, producer)
    value2 = await cache.get_or_set("demo", 60, producer)

    assert value1 == {"ok": True}
    assert value2 == {"ok": True}
    assert calls == 1
