"""Defense patterns resource."""

from __future__ import annotations

from typing import Any

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    SyncResource,
)


class DefensePatterns(SyncResource):
    _path = "/defense_patterns"

    def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return self._list(offset=offset, limit=limit, **kwargs)

    def get(self, identifier: str) -> dict[str, Any]:
        return self._get(identifier)


class AsyncDefensePatterns(AsyncResource):
    _path = "/defense_patterns"

    async def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return await self._list(offset=offset, limit=limit, **kwargs)

    async def get(self, identifier: str) -> dict[str, Any]:
        return await self._get(identifier)
