"""Opinions resource."""

from __future__ import annotations

from typing import Any

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    SyncResource,
    _parse_paginated,
)


class Opinions(SyncResource):
    _path = "/opinions"

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        filter: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._list(
            offset=offset, limit=limit,
            sort=sort, order=order, filter=filter,
            scope=scope, **kwargs,
        )

    def get(self, uuid: str) -> dict[str, Any]:
        return self._get(uuid)

    def grouped(
        self,
        *,
        type: str | None = None,
        verdict: str | None = None,
        source: str | None = None,
        observable_name: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        offset: int = 0,
        limit: int = 50,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "type": type, "verdict": verdict,
            "source": source, "observable_name": observable_name,
            "sort": sort, "order": order,
            "offset": offset, "limit": limit,
            "scope": scope, **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._http.get(f"{self._path}/grouped", params=params)
        return _parse_paginated(data)


class AsyncOpinions(AsyncResource):
    _path = "/opinions"

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        filter: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._list(
            offset=offset, limit=limit,
            sort=sort, order=order, filter=filter,
            scope=scope, **kwargs,
        )

    async def get(self, uuid: str) -> dict[str, Any]:
        return await self._get(uuid)

    async def grouped(
        self,
        *,
        type: str | None = None,
        verdict: str | None = None,
        source: str | None = None,
        observable_name: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        offset: int = 0,
        limit: int = 50,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "type": type, "verdict": verdict,
            "source": source, "observable_name": observable_name,
            "sort": sort, "order": order,
            "offset": offset, "limit": limit,
            "scope": scope, **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._http.get(
            f"{self._path}/grouped", params=params
        )
        return _parse_paginated(data)
