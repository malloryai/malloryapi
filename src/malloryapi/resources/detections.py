"""Detection packages, revisions, content manifests, and ZIP downloads."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    IntelScope,
    SyncResource,
    _parse_paginated,
)


class Detections(SyncResource):
    _path = "/detections"

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._list(
            offset=offset, limit=limit,
            sort=sort, order=order, **kwargs,
        )

    def get(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return self._get(identifier, params={"scope": scope})

    def revisions(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 100,
        scope: IntelScope | None = None,
    ) -> PaginatedResponse:
        data = self._sub(
            identifier,
            "revisions",
            params={"offset": offset, "limit": limit, "scope": scope},
        )
        return _parse_paginated(data)

    def content(
        self,
        identifier: str,
        *,
        revision_uuid: str | None = None,
        scope: IntelScope | None = None,
    ) -> dict[str, Any]:
        return self._sub(
            identifier,
            "content",
            params={"revision_uuid": revision_uuid, "scope": scope},
        )

    def download(
        self,
        identifier: str,
        *,
        revision_uuid: str | None = None,
        scope: IntelScope | None = None,
    ) -> bytes:
        """Return the revision ZIP archive as bytes."""
        return self._http.get_bytes(
            f"{self._path}/{quote(identifier, safe='')}/download",
            params={"revision_uuid": revision_uuid, "scope": scope},
        )


class AsyncDetections(AsyncResource):
    _path = "/detections"

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._list(
            offset=offset, limit=limit,
            sort=sort, order=order, **kwargs,
        )

    async def get(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._get(identifier, params={"scope": scope})

    async def revisions(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 100,
        scope: IntelScope | None = None,
    ) -> PaginatedResponse:
        data = await self._sub(
            identifier,
            "revisions",
            params={"offset": offset, "limit": limit, "scope": scope},
        )
        return _parse_paginated(data)

    async def content(
        self,
        identifier: str,
        *,
        revision_uuid: str | None = None,
        scope: IntelScope | None = None,
    ) -> dict[str, Any]:
        return await self._sub(
            identifier,
            "content",
            params={"revision_uuid": revision_uuid, "scope": scope},
        )

    async def download(
        self,
        identifier: str,
        *,
        revision_uuid: str | None = None,
        scope: IntelScope | None = None,
    ) -> bytes:
        """Return the revision ZIP archive as bytes."""
        return await self._http.get_bytes(
            f"{self._path}/{quote(identifier, safe='')}/download",
            params={"revision_uuid": revision_uuid, "scope": scope},
        )
