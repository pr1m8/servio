"""Dependency providers."""
from __future__ import annotations

from fastapi import Request

from servio.db.session import get_db_session


def get_redis(request: Request):
    """Return shared Redis client."""
    return request.app.state.redis


def get_cache(request: Request):
    """Return cache service."""
    return request.app.state.cache


def get_storage(request: Request):
    """Return storage backend."""
    return request.app.state.storage
