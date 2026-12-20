"""Ingest files resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi.resources._base import AsyncResource, SyncResource


class IngestFiles(SyncResource):
    _path = "/ingest-files"

    def formats(self) -> dict[str, Any]:
        """List supported scanner/report formats (e.g. ``trivy_json_v2``)."""
        return self._http.get(f"{self._path}/formats")

    def format_example(self, format_name: str) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/formats/{quote(format_name, safe='')}/example"
        )

    def format_schema(self, format_name: str) -> dict[str, Any]:
        """JSON schema for a format; only some formats publish one (404 otherwise)."""
        return self._http.get(
            f"{self._path}/formats/{quote(format_name, safe='')}/schema"
        )

    def cleanup(self, job_uuid: str) -> dict[str, Any]:
        return self._http.get(f"{self._path}/cleanups/{quote(job_uuid, safe='')}")


class AsyncIngestFiles(AsyncResource):
    _path = "/ingest-files"

    async def formats(self) -> dict[str, Any]:
        """List supported scanner/report formats (e.g. ``trivy_json_v2``)."""
        return await self._http.get(f"{self._path}/formats")

    async def format_example(self, format_name: str) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/formats/{quote(format_name, safe='')}/example"
        )

    async def format_schema(self, format_name: str) -> dict[str, Any]:
        """JSON schema for a format; only some formats publish one (404 otherwise)."""
        return await self._http.get(
            f"{self._path}/formats/{quote(format_name, safe='')}/schema"
        )

    async def cleanup(self, job_uuid: str) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/cleanups/{quote(job_uuid, safe='')}")
