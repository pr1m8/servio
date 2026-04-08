"""Feature flags for Servio apps."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class AppFeatures:
    """Runtime feature toggles."""

    enable_otel: bool = True
    enable_prometheus: bool = True
    enable_request_logging: bool = True
    enable_cache: bool = True
    enable_rate_limit: bool = True
    enable_idempotency: bool = True
    enable_storage: bool = True
