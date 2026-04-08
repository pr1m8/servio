"""Typed settings models for Servio."""
from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ServioSettings(BaseSettings):
    """Typed environment-driven settings for the runtime."""

    model_config = SettingsConfigDict(
        env_prefix="SERVIO_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "servio"
    env: str = "local"
    host: str = "0.0.0.0"
    port: int = 8000

    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/servio"
    db_echo: bool = False

    redis_url: str = "redis://localhost:6379/0"

    otlp_endpoint: str = "http://localhost:4317"
    enable_otel: bool = True
    enable_prometheus: bool = True
    enable_request_logging: bool = True

    s3_endpoint: str = "http://localhost:9000"
    s3_access_key: str = "minioadmin"
    s3_secret_key: str = "minioadmin"
    s3_bucket: str = "servio"
    s3_region: str = "us-east-1"
    s3_secure: bool = False

    cache_namespace: str = "cache"
    cache_version: str = "v1"
    cache_default_ttl_seconds: int = 300
    cache_ttl_jitter_ratio: float = Field(default=0.1, ge=0.0, le=1.0)

    rate_limit_default_requests: int = 60
    rate_limit_default_window_seconds: int = 60

    idempotency_default_ttl_seconds: int = 3600
