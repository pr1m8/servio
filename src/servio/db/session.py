"""Session factory and dependency helpers."""
from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Any

from fastapi import Request


def create_session_factory(engine: Any) -> Any:
    """Create an async sessionmaker."""
    try:
        from sqlalchemy.ext.asyncio import async_sessionmaker
        return async_sessionmaker(bind=engine, expire_on_commit=False, autoflush=False)
    except Exception as exc:
        raise RuntimeError("Database extras are not installed.") from exc


async def get_db_session(request: Request) -> AsyncIterator[Any]:
    """Yield a request-scoped database session."""
    session_factory = request.app.state.session_factory
    async with session_factory() as session:
        yield session
