"""Storage models."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class UploadResult:
    """Object upload metadata."""
    bucket: str
    key: str
    etag: str | None = None


@dataclass(slots=True, frozen=True)
class S3ObjectInfo:
    """Object info metadata."""
    bucket: str
    key: str
    size: int | None = None
    content_type: str | None = None
