"""Observables resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    SyncResource,
    _parse_paginated,
)


class Observables(SyncResource):
    _path = "/observables"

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
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            filter=filter,
            scope=scope,
            **kwargs,
        )

    def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(json=data)

    def enrichment_providers(self) -> dict[str, Any]:
        return self._http.get(f"{self._path}/enrichment-providers")

    def sources(self) -> dict[str, Any]:
        return self._http.get(f"{self._path}/sources")

    def tag_options(self, *, scope: str | None = None, **kwargs: Any) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/tags",
            params={"scope": scope, **kwargs},
        )

    def get(self, uuid: str) -> dict[str, Any]:
        return self._get(uuid)

    def get_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        scope: str | None = None,
    ) -> dict[str, Any]:
        params = {"scope": scope} if scope else None
        return self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}/{quote(name, safe='')}",
            params=params,
        )

    def update(self, uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._patch(uuid, json=data)

    def delete(self, uuid: str) -> Any:
        return self._delete(uuid)

    def entities(
        self,
        uuid: str,
        *,
        entity_type: str | None = None,
        offset: int = 0,
        limit: int = 100,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = self._sub(
            uuid,
            "entities",
            params={
                "entity_type": entity_type,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    def entities_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        entity_type: str | None = None,
        offset: int = 0,
        limit: int = 100,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}"
            f"/{quote(name, safe='')}/entities",
            params={
                "entity_type": entity_type,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    def tags(self, uuid: str) -> dict[str, Any]:
        return self._sub(uuid, "tags")

    def replace_tags(
        self, uuid: str, tags: list[str], *, tag_match: str | None = None
    ) -> dict[str, Any]:
        return self._http.put(
            f"{self._path}/{quote(uuid, safe='')}/tags",
            json={"tags": tags},
            params={"tag_match": tag_match},
        )

    def export(
        self,
        *,
        format: str | None = None,
        tag: list[str] | None = None,
        tag_match: str | None = None,
        tenant_tags: bool | None = None,
        if_none_match: str | None = None,
    ) -> bytes:
        """Download your tagged observables as raw bytes.

        ``format`` is ``jsonl`` (default), ``csv`` or ``stix``. Pass a previous
        ETag as ``if_none_match``; an unchanged export answers 304, which raises
        ``APIError``.
        """
        return self._http.get_bytes(
            f"{self._path}/export",
            params={
                "format": format,
                "tag": tag,
                "tag_match": tag_match,
                "tenant_tags": tenant_tags,
            },
            headers={"If-None-Match": if_none_match},
        )

    def bulk_tag(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"{self._path}/tags/bulk", json=data)

    def opinions(
        self,
        uuid: str,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "scope": scope,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._sub(uuid, "opinions", params=params)
        return _parse_paginated(data)

    def opinions_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "scope": scope,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}"
            f"/{quote(name, safe='')}/opinions",
            params=params,
        )
        return _parse_paginated(data)


class AsyncObservables(AsyncResource):
    _path = "/observables"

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
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            filter=filter,
            scope=scope,
            **kwargs,
        )

    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(json=data)

    async def enrichment_providers(self) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/enrichment-providers")

    async def sources(self) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/sources")

    async def tag_options(
        self, *, scope: str | None = None, **kwargs: Any
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/tags",
            params={"scope": scope, **kwargs},
        )

    async def get(self, uuid: str) -> dict[str, Any]:
        return await self._get(uuid)

    async def get_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        scope: str | None = None,
    ) -> dict[str, Any]:
        params = {"scope": scope} if scope else None
        return await self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}/{quote(name, safe='')}",
            params=params,
        )

    async def update(self, uuid: str, data: dict[str, Any]) -> dict[str, Any]:
        return await self._patch(uuid, json=data)

    async def delete(self, uuid: str) -> Any:
        return await self._delete(uuid)

    async def entities(
        self,
        uuid: str,
        *,
        entity_type: str | None = None,
        offset: int = 0,
        limit: int = 100,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = await self._sub(
            uuid,
            "entities",
            params={
                "entity_type": entity_type,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    async def entities_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        entity_type: str | None = None,
        offset: int = 0,
        limit: int = 100,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = await self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}"
            f"/{quote(name, safe='')}/entities",
            params={
                "entity_type": entity_type,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    async def tags(self, uuid: str) -> dict[str, Any]:
        return await self._sub(uuid, "tags")

    async def replace_tags(
        self, uuid: str, tags: list[str], *, tag_match: str | None = None
    ) -> dict[str, Any]:
        return await self._http.put(
            f"{self._path}/{quote(uuid, safe='')}/tags",
            json={"tags": tags},
            params={"tag_match": tag_match},
        )

    async def export(
        self,
        *,
        format: str | None = None,
        tag: list[str] | None = None,
        tag_match: str | None = None,
        tenant_tags: bool | None = None,
        if_none_match: str | None = None,
    ) -> bytes:
        """Download your tagged observables as raw bytes.

        ``format`` is ``jsonl`` (default), ``csv`` or ``stix``. Pass a previous
        ETag as ``if_none_match``; an unchanged export answers 304, which raises
        ``APIError``.
        """
        return await self._http.get_bytes(
            f"{self._path}/export",
            params={
                "format": format,
                "tag": tag,
                "tag_match": tag_match,
                "tenant_tags": tenant_tags,
            },
            headers={"If-None-Match": if_none_match},
        )

    async def bulk_tag(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(f"{self._path}/tags/bulk", json=data)

    async def opinions(
        self,
        uuid: str,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "scope": scope,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._sub(uuid, "opinions", params=params)
        return _parse_paginated(data)

    async def opinions_by_type_name(
        self,
        observable_type: str,
        name: str,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        scope: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "scope": scope,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._http.get(
            f"{self._path}/{quote(observable_type, safe='')}"
            f"/{quote(name, safe='')}/opinions",
            params=params,
        )
        return _parse_paginated(data)
