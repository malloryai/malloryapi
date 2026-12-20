"""Selection resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi.resources._base import AsyncResource, SyncResource


class Selection(SyncResource):
    _path = "/selection"

    def fields(
        self, entity_type: str, *, enrichment_type: str | None = None
    ) -> dict[str, Any]:
        return self._sub(
            entity_type, "fields", params={"enrichment_type": enrichment_type}
        )

    def validate(self, entity_type: str, data: dict[str, Any]) -> dict[str, Any]:
        return self._post(
            f"{self._path}/{quote(entity_type, safe='')}/validate", json=data
        )


class AsyncSelection(AsyncResource):
    _path = "/selection"

    async def fields(
        self, entity_type: str, *, enrichment_type: str | None = None
    ) -> dict[str, Any]:
        return await self._sub(
            entity_type, "fields", params={"enrichment_type": enrichment_type}
        )

    async def validate(self, entity_type: str, data: dict[str, Any]) -> dict[str, Any]:
        return await self._post(
            f"{self._path}/{quote(entity_type, safe='')}/validate", json=data
        )
