"""Rate limit decorators."""
from __future__ import annotations

import functools
import inspect
from typing import Any

from fastapi import HTTPException, Request


def rate_limit(*, requests: int, window_seconds: int) -> Any:
    """Apply a fixed-window rate limit to an endpoint."""
    def decorator(func: Any) -> Any:
        signature = inspect.signature(func)

        @functools.wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            bound = signature.bind(*args, **kwargs)
            bound.apply_defaults()
            request = next(value for value in bound.arguments.values() if isinstance(value, Request))
            limiter = request.app.state.rate_limit
            key = f"{request.method}:{request.url.path}:{request.client.host if request.client else 'unknown'}"
            allowed, _ = await limiter.fixed_window(key, limit=requests, window_seconds=window_seconds)
            if not allowed:
                raise HTTPException(status_code=429, detail="Too many requests")
            return await func(*args, **kwargs)
        return wrapper
    return decorator
