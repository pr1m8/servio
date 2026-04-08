"""Async S3-compatible storage helpers."""
from __future__ import annotations

import json
from typing import Any

from servio.storage.models import S3ObjectInfo, UploadResult


class S3Storage:
    """Minimal aiobotocore-based S3/MinIO adapter."""

    def __init__(
        self,
        *,
        endpoint_url: str,
        access_key: str,
        secret_key: str,
        region: str,
        secure: bool,
    ) -> None:
        self._endpoint_url = endpoint_url
        self._access_key = access_key
        self._secret_key = secret_key
        self._region = region
        self._secure = secure

    async def _client(self) -> Any:
        """Create an aiobotocore S3 client."""
        try:
            from aiobotocore.session import get_session
        except Exception as exc:
            raise RuntimeError("Storage extras are not installed.") from exc

        session = get_session()
        return session.create_client(
            "s3",
            endpoint_url=self._endpoint_url,
            aws_access_key_id=self._access_key,
            aws_secret_access_key=self._secret_key,
            region_name=self._region,
            use_ssl=self._secure,
        )

    async def ensure_bucket(self, bucket: str) -> None:
        """Ensure a bucket exists."""
        async with await self._client() as client:
            try:
                await client.head_bucket(Bucket=bucket)
            except Exception:
                await client.create_bucket(Bucket=bucket)

    async def put_bytes(self, bucket: str, key: str, body: bytes, *, content_type: str | None = None) -> UploadResult:
        """Upload bytes."""
        async with await self._client() as client:
            response = await client.put_object(Bucket=bucket, Key=key, Body=body, ContentType=content_type or "application/octet-stream")
            return UploadResult(bucket=bucket, key=key, etag=response.get("ETag"))

    async def put_text(self, bucket: str, key: str, text: str) -> UploadResult:
        """Upload UTF-8 text."""
        return await self.put_bytes(bucket, key, text.encode("utf-8"), content_type="text/plain; charset=utf-8")

    async def put_json(self, bucket: str, key: str, value: object) -> UploadResult:
        """Upload JSON."""
        payload = json.dumps(value).encode("utf-8")
        return await self.put_bytes(bucket, key, payload, content_type="application/json")

    async def get_bytes(self, bucket: str, key: str) -> bytes:
        """Download bytes."""
        async with await self._client() as client:
            response = await client.get_object(Bucket=bucket, Key=key)
            async with response["Body"] as stream:
                return await stream.read()

    async def delete_object(self, bucket: str, key: str) -> None:
        """Delete an object."""
        async with await self._client() as client:
            await client.delete_object(Bucket=bucket, Key=key)

    async def stat_object(self, bucket: str, key: str) -> S3ObjectInfo:
        """Return object metadata."""
        async with await self._client() as client:
            response = await client.head_object(Bucket=bucket, Key=key)
            return S3ObjectInfo(
                bucket=bucket,
                key=key,
                size=response.get("ContentLength"),
                content_type=response.get("ContentType"),
            )
