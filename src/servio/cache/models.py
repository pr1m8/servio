"""Cache models."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True, frozen=True)
class CacheEnvelope:
    """Stored cache payload and metadata."""

    value: Any
    cached_at_epoch_ms: int
    ttl_seconds: int

    def age_seconds(self, now_epoch_ms: int) -> float:
        """Return age in seconds."""
        return max(0.0, (now_epoch_ms - self.cached_at_epoch_ms) / 1000.0)
