"""Example production API using Servio."""
from __future__ import annotations

from fastapi import APIRouter, Request

from servio import cache_response, create_app, idempotent, rate_limit

router = APIRouter(prefix="/api", tags=["example"])


@router.get("/users/{user_id}")
@cache_response(ttl_seconds=120, key_template="user:{user_id}")
async def get_user(user_id: int, request: Request) -> dict[str, object]:
    """Return a demo user payload."""
    return {"id": user_id, "name": f"user-{user_id}", "source": "example"}


@router.post("/payments")
@idempotent(ttl_seconds=3600)
async def create_payment(request: Request) -> dict[str, str]:
    """Create a demo payment result."""
    return {"status": "created"}


@router.get("/reports")
@rate_limit(requests=5, window_seconds=60)
async def reports(request: Request) -> dict[str, str]:
    """Return a rate-limited report payload."""
    return {"status": "ok"}


@router.post("/uploads/demo")
async def upload_demo(request: Request) -> dict[str, str]:
    """Placeholder upload endpoint."""
    return {"status": "accepted"}


app = create_app()
app.include_router(router)
