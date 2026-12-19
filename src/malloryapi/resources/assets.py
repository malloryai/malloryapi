"""Assets resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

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

    def live_catalog(self, *, plugins: list[str] | None = None) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/live/catalog", params={"plugins": plugins}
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

    async def live_catalog(
        self, *, plugins: list[str] | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/live/catalog", params={"plugins": plugins}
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
