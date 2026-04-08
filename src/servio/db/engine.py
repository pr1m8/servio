"""SQLAlchemy engine helpers."""
from __future__ import annotations

from typing import Any


def create_engine(database_url: str, *, echo: bool = False) -> Any:
    """Create an async SQLAlchemy engine lazily and safely."""
    try:
        from sqlalchemy.ext.asyncio import create_async_engine
        return create_async_engine(database_url, echo=echo, pool_pre_ping=True)
    except Exception as exc:
        raise RuntimeError("Database extras are not installed.") from exc
