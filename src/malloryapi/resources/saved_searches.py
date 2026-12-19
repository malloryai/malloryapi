"""Saved searches resource."""

from __future__ import annotations

from typing import Any

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    SyncResource,
    _parse_paginated,
)


class SavedSearches(SyncResource):
    _path = "/saved-searches"

    def list(self) -> PaginatedResponse:
        return _parse_paginated(self._http.get(self._path))

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(json=data)

    def get(self, uuid: str) -> dict[str, Any]:
        return self._get(uuid)

    def update(self, uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(uuid, json=data)

    def delete(self, uuid: str) -> None:
        return self._delete(uuid)

    def preview(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"{self._path}/preview", json=data)

    def schema(self) -> dict[str, Any]:
        return self._http.get(f"{self._path}/schema")

    def results(
        self, uuid: str, *, limit: int | None = None, cursor: str | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._sub(uuid, "results", params={"limit": limit, "cursor": cursor})
        )


class AsyncSavedSearches(AsyncResource):
    _path = "/saved-searches"

    async def list(self) -> PaginatedResponse:
        return _parse_paginated(await self._http.get(self._path))

    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(json=data)

    async def get(self, uuid: str) -> dict[str, Any]:
        return await self._get(uuid)

    async def update(self, uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return await self._patch(uuid, json=data)

    async def delete(self, uuid: str) -> None:
        return await self._delete(uuid)

    async def preview(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(f"{self._path}/preview", json=data)

    async def schema(self) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/schema")

    async def results(
        self, uuid: str, *, limit: int | None = None, cursor: str | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._sub(uuid, "results", params={"limit": limit, "cursor": cursor})
        )
