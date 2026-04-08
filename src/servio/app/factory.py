"""Servio app factory."""
from __future__ import annotations

from collections.abc import Iterable

from fastapi import FastAPI

from servio.app.features import AppFeatures
from servio.app.lifespan import build_lifespan
from servio.app.plugins import PluginRegistry, ServioPlugin
from servio.health.routes import router as health_router
from servio.observability.metrics import setup_prometheus
from servio.observability.tracing import instrument_fastapi
from servio.middleware.request_logging import request_logging_middleware
from servio.settings.models import ServioSettings


def create_app(
    settings: ServioSettings | None = None,
    *,
    features: AppFeatures | None = None,
    plugins: Iterable[ServioPlugin] | None = None,
) -> FastAPI:
    """Create and configure a FastAPI app."""
    settings = settings or ServioSettings()
    features = features or AppFeatures(
        enable_otel=settings.enable_otel,
        enable_prometheus=settings.enable_prometheus,
        enable_request_logging=settings.enable_request_logging,
    )
    registry = PluginRegistry(plugins)

    app = FastAPI(
        title=settings.app_name,
        lifespan=build_lifespan(registry),
    )
    app.state.settings = settings
    app.state.features = features

    if features.enable_request_logging:
        app.middleware("http")(request_logging_middleware)

    app.include_router(health_router)

    if features.enable_otel:
        instrument_fastapi(app)

    if features.enable_prometheus:
        setup_prometheus(app)

    registry.setup(app)
    return app
