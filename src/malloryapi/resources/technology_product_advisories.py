"""Technology product advisories resource."""

from __future__ import annotations

from typing import Any

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import AsyncResource, IntelScope, SyncResource


class TechnologyProductAdvisories(SyncResource):
    _path = "/technology_product_advisories"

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
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            **kwargs,
        )

    def get(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return self._get(identifier, params={"scope": scope})

    def sources(self, *, scope: IntelScope | None = None) -> Any:
        return self._http.get(f"{self._path}/sources", params={"scope": scope})

    def export(
        self,
        identifier: str,
        *,
        relationships_created_after: str | None = None,
        relationships_created_before: str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        return self._sub(
            identifier,
            "export",
            params={
                "relationships_created_after": relationships_created_after,
                "relationships_created_before": relationships_created_before,
                **kwargs,
            },
        )

    def products(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "products", params=kwargs)

    def vulnerabilities(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "vulnerabilities", params=kwargs)


class AsyncTechnologyProductAdvisories(AsyncResource):
    _path = "/technology_product_advisories"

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
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            **kwargs,
        )

    async def get(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._get(identifier, params={"scope": scope})

    async def sources(self, *, scope: IntelScope | None = None) -> Any:
        return await self._http.get(
            f"{self._path}/sources", params={"scope": scope}
        )

    async def export(
        self,
        identifier: str,
        *,
        relationships_created_after: str | None = None,
        relationships_created_before: str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        return await self._sub(
            identifier,
            "export",
            params={
                "relationships_created_after": relationships_created_after,
                "relationships_created_before": relationships_created_before,
                **kwargs,
            },
        )

    async def products(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "products", params=kwargs)

    async def vulnerabilities(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "vulnerabilities", params=kwargs)
