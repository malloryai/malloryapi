"""Sources resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import AsyncResource, SyncResource, _parse_paginated


def _q(value: str) -> str:
    return quote(value, safe="")


class Sources(SyncResource):
    _path = "/sources"

    def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return self._list(offset=offset, limit=limit, **kwargs)

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(json=data)

    def statistics(self, source: str) -> dict[str, Any]:
        return self._http.get(f"{self._path}/{_q(source)}/statistics")

    def scan_config(self, source: str) -> dict[str, Any]:
        return self._http.get(f"{self._path}/{_q(source)}/scan-config")

    def ingest_files(self, source_uuid: str) -> dict[str, Any]:
        return self._http.get(f"{self._path}/{_q(source_uuid)}/ingest-files")

    def clear_ingest_files(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{_q(source_uuid)}/ingest-files/clear", json=data
        )

    def set_ingest_enablement(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{_q(source_uuid)}/ingest-files/enablement", json=data
        )

    def create_upload(self, source_uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"{self._path}/{_q(source_uuid)}/uploads", json=data)

    def complete_upload(self, source_uuid: str, upload_uuid: str) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{_q(source_uuid)}/uploads/{_q(upload_uuid)}/complete"
        )

    def imports(
        self,
        source_uuid: str,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports",
            params={"offset": offset, "limit": limit},
        )

    def submit_import(self, source_uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"{self._path}/{_q(source_uuid)}/imports", json=data)

    def get_import(self, source_uuid: str, import_uuid: str) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}"
        )

    def preview_import(self, source_uuid: str, import_uuid: str) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/preview"
        )

    def cancel_import(
        self, source_uuid: str, import_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/cancel",
            json=data,
        )

    def retry_import(
        self, source_uuid: str, import_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/retry",
            json=data,
        )

    def product_instances(
        self,
        source_uuid: str,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/{_q(source_uuid)}/product-instances",
                params={"offset": offset, "limit": limit},
            )
        )


class AsyncSources(AsyncResource):
    _path = "/sources"

    async def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return await self._list(offset=offset, limit=limit, **kwargs)

    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(json=data)

    async def statistics(self, source: str) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/{_q(source)}/statistics")

    async def scan_config(self, source: str) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/{_q(source)}/scan-config")

    async def ingest_files(self, source_uuid: str) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/{_q(source_uuid)}/ingest-files")

    async def clear_ingest_files(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{_q(source_uuid)}/ingest-files/clear", json=data
        )

    async def set_ingest_enablement(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{_q(source_uuid)}/ingest-files/enablement", json=data
        )

    async def create_upload(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(f"{self._path}/{_q(source_uuid)}/uploads", json=data)

    async def complete_upload(
        self, source_uuid: str, upload_uuid: str
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{_q(source_uuid)}/uploads/{_q(upload_uuid)}/complete"
        )

    async def imports(
        self,
        source_uuid: str,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports",
            params={"offset": offset, "limit": limit},
        )

    async def submit_import(
        self, source_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(f"{self._path}/{_q(source_uuid)}/imports", json=data)

    async def get_import(self, source_uuid: str, import_uuid: str) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}"
        )

    async def preview_import(
        self, source_uuid: str, import_uuid: str
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/preview"
        )

    async def cancel_import(
        self, source_uuid: str, import_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/cancel",
            json=data,
        )

    async def retry_import(
        self, source_uuid: str, import_uuid: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{_q(source_uuid)}/imports/{_q(import_uuid)}/retry",
            json=data,
        )

    async def product_instances(
        self,
        source_uuid: str,
        *,
        offset: int | None = None,
        limit: int | None = None,
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/{_q(source_uuid)}/product-instances",
                params={"offset": offset, "limit": limit},
            )
        )
