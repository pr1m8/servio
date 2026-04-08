"""Rate limit service tests."""
from __future__ import annotations

import pytest

from servio.rate_limit.service import RateLimitService


class FakeRedis:
    def __init__(self) -> None:
        self.counters: dict[str, int] = {}
        self.zsets: dict[str, list[tuple[str, float]]] = {}

    async def incr(self, key: str) -> int:
        self.counters[key] = self.counters.get(key, 0) + 1
        return self.counters[key]

    async def expire(self, key: str, ttl: int) -> None:
        return None

    async def zadd(self, key: str, mapping: dict[str, float]) -> None:
        self.zsets.setdefault(key, [])
        for member, score in mapping.items():
            self.zsets[key].append((member, score))

    async def zremrangebyscore(self, key: str, min_score: float, max_score: float) -> None:
        self.zsets[key] = [
            item for item in self.zsets.get(key, [])
            if not (min_score <= item[1] <= max_score)
        ]

    async def zcard(self, key: str) -> int:
        return len(self.zsets.get(key, []))


@pytest.mark.asyncio
async def test_fixed_window_basic() -> None:
    service = RateLimitService(FakeRedis())
    allowed1, _ = await service.fixed_window("demo", limit=2, window_seconds=60)
    allowed2, _ = await service.fixed_window("demo", limit=2, window_seconds=60)
    allowed3, _ = await service.fixed_window("demo", limit=2, window_seconds=60)
    assert allowed1 is True
    assert allowed2 is True
    assert allowed3 is False
