"""Idempotency decorators."""
from __future__ import annotations

import functools
import inspect
from typing import Any

from fastapi import Request


def idempotent(*, ttl_seconds: int = 3600, header_name: str = "idempotency-key") -> Any:
    """Replay prior responses for duplicate idempotent requests."""
    def decorator(func: Any) -> Any:
        signature = inspect.signature(func)

        @functools.wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()
            request = next(value for value in bound.arguments.values() if isinstance(value, Request))
            service = request.app.state.idempotency
            idem_key = request.headers.get(header_name)
            if not idem_key:
                return await func(*args, **kwargs)
            existing = await service.get(idem_key)
            if existing is not None:
                return existing
            value = await func(*args, **kwargs)
            await service.set(idem_key, value, ttl_seconds)
            return value
        return wrapper
    return decorator
