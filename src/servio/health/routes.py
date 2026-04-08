"""Health and readiness routes."""
from __future__ import annotations

from fastapi import APIRouter, Request

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    """Basic liveness endpoint."""
    return {"status": "ok"}


@router.get("/ready")
async def ready(request: Request) -> dict[str, str]:
    """Basic readiness check touching Redis when configured."""
    status = {"status": "ok"}
    redis_client = getattr(request.app.state, "redis", None)
    if redis_client is not None:
        try:
            await redis_client.ping()
            status["redis"] = "ok"
        except Exception:
            status["redis"] = "down"
            status["status"] = "degraded"
    return status
