"""Prometheus metrics helpers."""
from __future__ import annotations

from fastapi import FastAPI


def setup_prometheus(app: FastAPI) -> None:
    """Best-effort Prometheus instrumentation."""
    try:
        from prometheus_fastapi_instrumentator import Instrumentator
        Instrumentator().instrument(app).expose(app, endpoint="/metrics", include_in_schema=False)
    except Exception:
        return
