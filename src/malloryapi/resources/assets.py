"""Assets resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import _parse_paginated
from malloryapi.resources.asset_exposure import (
    AssetExposure,
    AsyncAssetExposure,
)


def _match_path(entity_type: str, entity_uuid: str) -> str:
    return (
        "/assets/matches/"
        f"{quote(entity_type, safe='')}/{quote(entity_uuid, safe='')}"
    )


def _matched_assets_path(
    entity_type: str, entity_uuid: str, source_table: str
) -> str:
    return (
        f"{_match_path(entity_type, entity_uuid)}/assets/"
        f"{quote(source_table, safe='')}"
    )


class Assets(AssetExposure):
    _path = "/assets"

    # -- per-asset inventory -------------------------------------------

    def _asset_page(
        self, asset_uuid: str, sub: str, params: dict[str, Any] | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(self._sub(asset_uuid, sub, params=params))

    def list(
        self, *, limit: int | None = None, cursor: str | None = None, **filters: Any
    ) -> PaginatedResponse:
        return self._list(limit=limit, cursor=cursor, **filters)

    def get(self, asset_uuid: str) -> dict[str, Any]:
        return self._get(asset_uuid)

    def set_tags(self, asset_uuid: str, mallory_tags: list[str]) -> dict[str, Any]:
        return self._patch(asset_uuid, json={"mallory_tags": mallory_tags})

    def by_identifier(
        self,
        identifier_type: str,
        value: str,
        *,
        asset_class: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/by-identifier",
                params={
                    "type": identifier_type,
                    "value": value,
                    "class": asset_class,
                    **kwargs,
                },
            )
        )

    def groups(
        self,
        group_by: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/groups",
                params={
                    "group_by": group_by,
                    "limit": limit,
                    "cursor": cursor,
                    **filters,
                },
            )
        )

    def discovery(self, asset_uuid: str) -> dict[str, Any] | None:
        return self._sub(asset_uuid, "discovery")

    def organizations(self, asset_uuid: str) -> PaginatedResponse:
        return self._asset_page(asset_uuid, "organizations")

    def issues(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "issues", {"limit": limit, "cursor": cursor, **filters}
        )

    def issues_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return self._asset_page(asset_uuid, "issues/history", {"days": days})

    def packages(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "packages", {"limit": limit, "cursor": cursor, **filters}
        )

    def packages_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return self._asset_page(asset_uuid, "packages/history", {"days": days})

    def products(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "products", {"limit": limit, "cursor": cursor, **filters}
        )

    def products_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return self._asset_page(asset_uuid, "products/history", {"days": days})

    def vulnerabilities(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "vulnerabilities", {"limit": limit, "cursor": cursor, **filters}
        )

    def vulnerabilities_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "vulnerabilities/history", {"days": days}
        )

    def merge_requests(
        self, asset_uuid: str, *, limit: int | None = None, cursor: str | None = None
    ) -> PaginatedResponse:
        return self._asset_page(
            asset_uuid, "merge-requests", {"limit": limit, "cursor": cursor}
        )

    def merge_status(
        self, *, asset_uuid: list[str] | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/merge-status", params={"asset_uuid": asset_uuid}
            )
        )

    # -- link overrides ------------------------------------------------

    def link_overrides(
        self,
        *,
        record_uuid: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{self._path}/link-overrides",
                params={"record_uuid": record_uuid, "limit": limit, "offset": offset},
            )
        )

    def create_link_override(self, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(f"{self._path}/link-overrides", json=data)

    def delete_link_override(self, override_uuid: str) -> None:
        return self._http.delete(
            f"{self._path}/link-overrides/{quote(override_uuid, safe='')}"
        )

    # -- tables ----------------------------------------------------------

    def tables(
        self,
        *,
        plugin: str | None = None,
        cached_only: bool | None = None,
        layer: str | None = None,
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/tables",
            params={"plugin": plugin, "cached_only": cached_only, "layer": layer},
        )

    def table_schema(
        self, plugin: str, table: str, *, layer: str | None = None
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/tables/{quote(plugin, safe='')}/"
            f"{quote(table, safe='')}/schema",
            params={"layer": layer},
        )

    def search_live_tables(
        self, plugin: str, q: str, *, limit: int | None = None
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/live/plugins/{quote(plugin, safe='')}/tables/search",
            params={"q": q, "limit": limit},
        )

    def live_catalog(
        self,
        *,
        plugins: list[str] | None = None,
        table_name_contains: str | None = None,
        include_columns: bool | None = None,
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/live/catalog",
            params={
                "plugins": plugins,
                "table_name_contains": table_name_contains,
                "include_columns": include_columns,
            },
        )

    def list_matches(
        self,
        *,
        sort: str = "asset_count",
        order: str = "desc",
        offset: int = 0,
        limit: int = 50,
        **kwargs: Any,
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/matches",
            params={
                "sort": sort,
                "order": order,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )

    def matches_summary(self) -> dict[str, Any]:
        return self._http.get(f"{self._path}/matches/summary")

    def list_vulnerability_matches(
        self,
        *,
        sort: str = "asset_count",
        order: str = "desc",
        offset: int = 0,
        limit: int = 50,
        trending_window: str = "1d",
        **kwargs: Any,
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/matches/vulnerabilities",
            params={
                "sort": sort,
                "order": order,
                "offset": offset,
                "limit": limit,
                "trending_window": trending_window,
                **kwargs,
            },
        )

    def story_matches(self, story_uuid: str) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/matches/story/{quote(story_uuid, safe='')}/matches"
        )

    def get_match(self, entity_type: str, entity_uuid: str) -> dict[str, Any]:
        return self._http.get(_match_path(entity_type, entity_uuid))

    def matched_assets(
        self,
        entity_type: str,
        entity_uuid: str,
        source_table: str,
        *,
        offset: int = 0,
        limit: int = 50,
    ) -> dict[str, Any]:
        return self._http.get(
            _matched_assets_path(entity_type, entity_uuid, source_table),
            params={"offset": offset, "limit": limit},
        )

    def query_matched_assets(
        self,
        entity_type: str,
        entity_uuid: str,
        source_table: str,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        return self._http.post(
            f"{_matched_assets_path(entity_type, entity_uuid, source_table)}/query",
            json=query,
        )

    def matched_assets_schema(
        self, entity_type: str, entity_uuid: str, source_table: str
    ) -> dict[str, Any]:
        return self._http.get(
            f"{_matched_assets_path(entity_type, entity_uuid, source_table)}/schema"
        )


class AsyncAssets(AsyncAssetExposure):
    _path = "/assets"

    # -- per-asset inventory -------------------------------------------

    async def _asset_page(
        self, asset_uuid: str, sub: str, params: dict[str, Any] | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(await self._sub(asset_uuid, sub, params=params))

    async def list(
        self, *, limit: int | None = None, cursor: str | None = None, **filters: Any
    ) -> PaginatedResponse:
        return await self._list(limit=limit, cursor=cursor, **filters)

    async def get(self, asset_uuid: str) -> dict[str, Any]:
        return await self._get(asset_uuid)

    async def set_tags(
        self, asset_uuid: str, mallory_tags: list[str]
    ) -> dict[str, Any]:
        return await self._patch(
            asset_uuid, json={"mallory_tags": mallory_tags}
        )

    async def by_identifier(
        self,
        identifier_type: str,
        value: str,
        *,
        asset_class: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/by-identifier",
                params={
                    "type": identifier_type,
                    "value": value,
                    "class": asset_class,
                    **kwargs,
                },
            )
        )

    async def groups(
        self,
        group_by: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/groups",
                params={
                    "group_by": group_by,
                    "limit": limit,
                    "cursor": cursor,
                    **filters,
                },
            )
        )

    async def discovery(self, asset_uuid: str) -> dict[str, Any] | None:
        return await self._sub(asset_uuid, "discovery")

    async def organizations(self, asset_uuid: str) -> PaginatedResponse:
        return await self._asset_page(asset_uuid, "organizations")

    async def issues(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "issues", {"limit": limit, "cursor": cursor, **filters}
        )

    async def issues_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return await self._asset_page(asset_uuid, "issues/history", {"days": days})

    async def packages(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "packages", {"limit": limit, "cursor": cursor, **filters}
        )

    async def packages_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return await self._asset_page(asset_uuid, "packages/history", {"days": days})

    async def products(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "products", {"limit": limit, "cursor": cursor, **filters}
        )

    async def products_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return await self._asset_page(asset_uuid, "products/history", {"days": days})

    async def vulnerabilities(
        self,
        asset_uuid: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        **filters: Any,
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "vulnerabilities", {"limit": limit, "cursor": cursor, **filters}
        )

    async def vulnerabilities_history(
        self, asset_uuid: str, *, days: int | None = None
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "vulnerabilities/history", {"days": days}
        )

    async def merge_requests(
        self, asset_uuid: str, *, limit: int | None = None, cursor: str | None = None
    ) -> PaginatedResponse:
        return await self._asset_page(
            asset_uuid, "merge-requests", {"limit": limit, "cursor": cursor}
        )

    async def merge_status(
        self, *, asset_uuid: list[str] | None = None
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/merge-status", params={"asset_uuid": asset_uuid}
            )
        )

    # -- link overrides ------------------------------------------------

    async def link_overrides(
        self,
        *,
        record_uuid: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{self._path}/link-overrides",
                params={"record_uuid": record_uuid, "limit": limit, "offset": offset},
            )
        )

    async def create_link_override(self, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(f"{self._path}/link-overrides", json=data)

    async def delete_link_override(self, override_uuid: str) -> None:
        return await self._http.delete(
            f"{self._path}/link-overrides/{quote(override_uuid, safe='')}"
        )

    # -- tables ----------------------------------------------------------

    async def tables(
        self,
        *,
        plugin: str | None = None,
        cached_only: bool | None = None,
        layer: str | None = None,
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/tables",
            params={"plugin": plugin, "cached_only": cached_only, "layer": layer},
        )

    async def table_schema(
        self, plugin: str, table: str, *, layer: str | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/tables/{quote(plugin, safe='')}/"
            f"{quote(table, safe='')}/schema",
            params={"layer": layer},
        )

    async def search_live_tables(
        self, plugin: str, q: str, *, limit: int | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/live/plugins/{quote(plugin, safe='')}/tables/search",
            params={"q": q, "limit": limit},
        )

    async def live_catalog(
        self,
        *,
        plugins: list[str] | None = None,
        table_name_contains: str | None = None,
        include_columns: bool | None = None,
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/live/catalog",
            params={
                "plugins": plugins,
                "table_name_contains": table_name_contains,
                "include_columns": include_columns,
            },
        )

    async def list_matches(
        self,
        *,
        sort: str = "asset_count",
        order: str = "desc",
        offset: int = 0,
        limit: int = 50,
        **kwargs: Any,
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/matches",
            params={
                "sort": sort,
                "order": order,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )

    async def matches_summary(self) -> dict[str, Any]:
        return await self._http.get(f"{self._path}/matches/summary")

    async def list_vulnerability_matches(
        self,
        *,
        sort: str = "asset_count",
        order: str = "desc",
        offset: int = 0,
        limit: int = 50,
        trending_window: str = "1d",
        **kwargs: Any,
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/matches/vulnerabilities",
            params={
                "sort": sort,
                "order": order,
                "offset": offset,
                "limit": limit,
                "trending_window": trending_window,
                **kwargs,
            },
        )

    async def story_matches(self, story_uuid: str) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/matches/story/{quote(story_uuid, safe='')}/matches"
        )

    async def get_match(
        self, entity_type: str, entity_uuid: str
    ) -> dict[str, Any]:
        return await self._http.get(_match_path(entity_type, entity_uuid))

    async def matched_assets(
        self,
        entity_type: str,
        entity_uuid: str,
        source_table: str,
        *,
        offset: int = 0,
        limit: int = 50,
    ) -> dict[str, Any]:
        return await self._http.get(
            _matched_assets_path(entity_type, entity_uuid, source_table),
            params={"offset": offset, "limit": limit},
        )

    async def query_matched_assets(
        self,
        entity_type: str,
        entity_uuid: str,
        source_table: str,
        query: dict[str, Any],
    ) -> dict[str, Any]:
        return await self._http.post(
            f"{_matched_assets_path(entity_type, entity_uuid, source_table)}/query",
            json=query,
        )

    async def matched_assets_schema(
        self, entity_type: str, entity_uuid: str, source_table: str
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{_matched_assets_path(entity_type, entity_uuid, source_table)}/schema"
        )
