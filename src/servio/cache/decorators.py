"""Cache decorators for FastAPI endpoints."""
from __future__ import annotations

import functools
import inspect
from typing import Any, ParamSpec, TypeVar

from fastapi import Request

P = ParamSpec("P")
T = TypeVar("T")


def cache_response(*, ttl_seconds: int, key_template: str) -> Any:
    """Cache JSON-serializable endpoint results in Redis."""

    def decorator(func: Any) -> Any:
        signature = inspect.signature(func)

        @functools.wraps(func)
        async def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()

            request = next(
                value for value in bound.arguments.values() if isinstance(value, Request)
            )
            cache = request.app.state.cache
            logical_key = key_template.format(**bound.arguments)
            cached = await cache.get(logical_key)
            if cached is not None:
                return cached
            value = await func(*args, **kwargs)
            await cache.set(logical_key, value, ttl_seconds)
            return value

        return wrapper

    return decorator
