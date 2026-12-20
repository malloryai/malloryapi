"""Entity-centric asset exposure routes (base class of Assets)."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import AsyncResource, SyncResource, _parse_paginated


class AssetExposure(SyncResource):
    _path = "/assets"

    def _entity(
        self, kind: str, uuid: str, leaf: str, params: dict[str, Any]
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/{kind}/{quote(uuid, safe='')}/{leaf}", params=params
            )
        )

    def _assets(
        self,
        kind: str,
        uuid: str,
        asset_class: str | None,
        limit: int | None,
        cursor: str | None,
        kwargs: dict[str, Any],
    ) -> PaginatedResponse:
        params = {"class": asset_class, "limit": limit, "cursor": cursor, **kwargs}
        return self._entity(kind, uuid, "assets", params)

    def vulnerability_assets(
        self,
        vulnerability_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._assets(
            "vulnerabilities", vulnerability_uuid, asset_class, limit, cursor, kwargs
        )

    def vulnerability_timeline(
        self, vulnerability_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return self._entity("vulnerabilities", vulnerability_uuid, "timeline", filters)

    def product_assets(
        self,
        technology_product_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._assets(
            "products", technology_product_uuid, asset_class, limit, cursor, kwargs
        )

    def product_timeline(
        self, technology_product_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return self._entity("products", technology_product_uuid, "timeline", filters)

    def package_assets(
        self,
        software_package_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._assets(
            "packages", software_package_uuid, asset_class, limit, cursor, kwargs
        )

    def package_timeline(
        self, software_package_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return self._entity("packages", software_package_uuid, "timeline", filters)

    def issue_assets(
        self,
        issue_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._assets("issues", issue_uuid, asset_class, limit, cursor, kwargs)

    def issue_timeline(self, issue_uuid: str, **filters: Any) -> PaginatedResponse:
        return self._entity("issues", issue_uuid, "timeline", filters)

    def story_assets(
        self,
        story_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._assets(
            "matches/story", story_uuid, asset_class, limit, cursor, kwargs
        )

    def observation_schema(self, source_table: str) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/issue-observations/{quote(source_table, safe='')}/schema"
        )

    def query_observations(
        self, source_table: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return self._post(
            f"{self._path}/issue-observations/{quote(source_table, safe='')}/query",
            json=data,
        )


class AsyncAssetExposure(AsyncResource):
    _path = "/assets"

    async def _entity(
        self, kind: str, uuid: str, leaf: str, params: dict[str, Any]
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/{kind}/{quote(uuid, safe='')}/{leaf}", params=params
            )
        )

    async def _assets(
        self,
        kind: str,
        uuid: str,
        asset_class: str | None,
        limit: int | None,
        cursor: str | None,
        kwargs: dict[str, Any],
    ) -> PaginatedResponse:
        params = {"class": asset_class, "limit": limit, "cursor": cursor, **kwargs}
        return await self._entity(kind, uuid, "assets", params)

    async def vulnerability_assets(
        self,
        vulnerability_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._assets(
            "vulnerabilities", vulnerability_uuid, asset_class, limit, cursor, kwargs
        )

    async def vulnerability_timeline(
        self, vulnerability_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return await self._entity(
            "vulnerabilities", vulnerability_uuid, "timeline", filters
        )

    async def product_assets(
        self,
        technology_product_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._assets(
            "products", technology_product_uuid, asset_class, limit, cursor, kwargs
        )

    async def product_timeline(
        self, technology_product_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return await self._entity(
            "products", technology_product_uuid, "timeline", filters
        )

    async def package_assets(
        self,
        software_package_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._assets(
            "packages", software_package_uuid, asset_class, limit, cursor, kwargs
        )

    async def package_timeline(
        self, software_package_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return await self._entity(
            "packages", software_package_uuid, "timeline", filters
        )

    async def issue_assets(
        self,
        issue_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._assets(
            "issues", issue_uuid, asset_class, limit, cursor, kwargs
        )

    async def issue_timeline(
        self, issue_uuid: str, **filters: Any
    ) -> PaginatedResponse:
        return await self._entity("issues", issue_uuid, "timeline", filters)

    async def story_assets(
        self,
        story_uuid: str,
        *,
        asset_class: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._assets(
            "matches/story", story_uuid, asset_class, limit, cursor, kwargs
        )

    async def observation_schema(self, source_table: str) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/issue-observations/{quote(source_table, safe='')}/schema"
        )

    async def query_observations(
        self, source_table: str, data: dict[str, Any]
    ) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/issue-observations/{quote(source_table, safe='')}/query",
            json=data,
        )
