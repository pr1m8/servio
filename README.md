# Servio

![PyPI](https://img.shields.io/pypi/v/servio)
![Python](https://img.shields.io/pypi/pyversions/servio)
![License](https://img.shields.io/github/license/pr1m8/servio)
![CI](https://github.com/pr1m8/servio/actions/workflows/ci.yml/badge.svg)
![Coverage](https://img.shields.io/codecov/c/github/pr1m8/servio)

Servio is an observability-first async backend runtime for FastAPI with
Redis-native primitives, SQLAlchemy session wiring, object-storage helpers,
and production-friendly infrastructure defaults.

## Why Servio

Servio packages the recurring platform concerns that show up in modern async
APIs:

- request lifecycle and startup resource management
- structured logging and correlation-friendly request middleware
- OpenTelemetry tracing and Prometheus metrics
- Redis for cache, rate limiting, idempotency, and lock-based coordination
- SQLAlchemy engine and session factory setup
- S3-compatible object storage for uploads and generated artifacts
- docs, examples, CI, Docker, and local infra

## Feature pillars

- FastAPI app factory with typed feature flags
- Lifespan-managed Redis, database, and storage clients
- OpenTelemetry tracing, Prometheus metrics, and request logging
- Redis cache, rate limiting, idempotency, and lock helpers
- MinIO/S3 helpers for object storage
- Plugin registry and typed plugin hooks
- Docker/compose-ready local development infra
- Example app, docs, dashboards, and testing support

## Quickstart

```bash
pdm install -G dev -G db -G redis -G observability -G storage
cp .env.example .env
make up
make app
```

## Architecture

```text
request -> middleware -> dependencies -> route -> services
                 |             |            |
                 +---- OTel ---+----- Redis/Postgres/Storage
```

## Example routes

- `GET /health`
- `GET /ready`
- `GET /api/users/{user_id}` cached response
- `POST /api/payments` idempotent endpoint
- `GET /api/reports` fixed-window rate limit
- `POST /api/uploads/demo` MinIO/S3-backed upload example

## Development workflow

```bash
make up
make urls
make app
make test
make coverage
make docs-serve
```

## Repo layout

- `src/servio/` runtime package
- `examples/production_api/` end-to-end demo app
- `infra/` local observability and storage stack
- `docs/` docs stub
- `.github/workflows/` CI and publish workflows
- `assets/` dashboards, screenshots, and reference material
