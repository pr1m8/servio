"""Application lifespan wiring."""
from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from servio.app.plugins import PluginRegistry
from servio.cache.service import CacheService
from servio.db.engine import create_engine
from servio.db.session import create_session_factory
from servio.idempotency.service import IdempotencyService
from servio.observability.logging import configure_logging
from servio.observability.tracing import configure_tracing
from servio.rate_limit.service import RateLimitService
from servio.redis.client import create_redis_client
from servio.storage.s3 import S3Storage


def build_lifespan(registry: PluginRegistry):
    """Return a configured FastAPI lifespan context manager."""

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        settings = app.state.settings

        logger = configure_logging(settings.app_name)
        app.state.logger = logger

        if settings.enable_otel:
            configure_tracing(settings.app_name, settings.otlp_endpoint)

        try:
            redis_client = create_redis_client(settings.redis_url)
            app.state.redis = redis_client
            app.state.cache = CacheService(
                redis_client,
                namespace=settings.cache_namespace,
                version=settings.cache_version,
            )
            app.state.rate_limit = RateLimitService(redis_client)
            app.state.idempotency = IdempotencyService(redis_client)
        except Exception:
            app.state.redis = None
            app.state.cache = None
            app.state.rate_limit = None
            app.state.idempotency = None

        try:
            engine = create_engine(settings.database_url, echo=settings.db_echo)
            app.state.engine = engine
            app.state.session_factory = create_session_factory(engine)
        except Exception:
            app.state.engine = None
            app.state.session_factory = None

        try:
            app.state.storage = S3Storage(
                endpoint_url=settings.s3_endpoint,
                access_key=settings.s3_access_key,
                secret_key=settings.s3_secret_key,
                region=settings.s3_region,
                secure=settings.s3_secure,
            )
        except Exception:
            app.state.storage = None

        await registry.startup(app)
        try:
            yield
        finally:
            await registry.shutdown(app)
            redis_client = getattr(app.state, "redis", None)
            if redis_client is not None:
                try:
                    await redis_client.aclose()
                except Exception:
                    pass
            engine = getattr(app.state, "engine", None)
            if engine is not None:
                try:
                    await engine.dispose()
                except Exception:
                    pass

    return lifespan
