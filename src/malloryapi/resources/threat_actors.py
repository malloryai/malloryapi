"""Threat actors resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    IntelScope,
    SyncResource,
    TrendingPeriod,
    _parse_paginated,
)


class ThreatActors(SyncResource):
    _path = "/actors"

    def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        filter: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return self._list(
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            filter=filter,
            **kwargs,
        )

    def trending(
        self, *, period: TrendingPeriod = "7d", **kwargs: Any
    ) -> PaginatedResponse:
        return self.list(sort=f"trending_{period}", **kwargs)

    def detections(
        self, identifier: str, *, offset: int = 0, limit: int = 100,
        kind: str | None = None, **kwargs: Any,
    ) -> PaginatedResponse:
        data = self._sub(
            identifier, "detections",
            params={"offset": offset, "limit": limit, "kind": kind, **kwargs},
        )
        return _parse_paginated(data)

    def get(
        self,
        identifier: str,
        *,
        require_unique: bool | None = None,
        scope: IntelScope | None = None,
    ) -> dict[str, Any]:
        return self._get(
            identifier, params={"require_unique": require_unique, "scope": scope}
        )

    def resolve(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/resolve",
            params={"identifier": identifier, "scope": scope},
        )

    def attack_pattern_evidence(
        self, evidence_uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/evidence/attack_patterns/{quote(evidence_uuid, safe='')}",
            params={"scope": scope},
        )

    def exploitation_evidence(
        self, evidence_uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return self._http.get(
            f"{self._path}/evidence/exploitations/{quote(evidence_uuid, safe='')}",
            params={"scope": scope},
        )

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

    def breaches(self, identifier: str, **kwargs: Any) -> PaginatedResponse:
        return _parse_paginated(self._sub(identifier, "breaches", params=kwargs))

    def breaches_overview(self, identifier: str, **kwargs: Any) -> PaginatedResponse:
        return _parse_paginated(
            self._sub(identifier, "breaches/overview", params=kwargs)
        )

    def similar(
        self,
        identifier: str,
        *,
        threshold: float = -1.0,
        offset: int = 0,
        limit: int = 10,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = self._sub(
            identifier,
            "similar",
            params={
                "threshold": threshold,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    def mentions(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "mentions", params=kwargs)

    def observables(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "observables", params=kwargs)

    def attack_patterns(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "attack_patterns", params=kwargs)

    def attack_patterns_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "attack_patterns/overview", params=kwargs)

    def exploitations(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "exploitations", params=kwargs)

    def exploitations_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "exploitations/overview", params=kwargs)

    def malware(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "malware", params=kwargs)

    def malware_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "malware/overview", params=kwargs)

    def source_geographies(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._sub(identifier, "source-geographies", params=params)
        return _parse_paginated(data)

    def source_geographies_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "source-geographies/overview", params=kwargs)

    def target_geographies(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._sub(identifier, "target-geographies", params=params)
        return _parse_paginated(data)

    def target_geographies_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "target-geographies/overview", params=kwargs)

    def target_industries(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = self._sub(identifier, "target-industries", params=params)
        return _parse_paginated(data)

    def target_industries_overview(self, identifier: str, **kwargs: Any) -> Any:
        return self._sub(identifier, "target-industries/overview", params=kwargs)

    def delete(self, identifier: str) -> Any:
        return self._delete(identifier)

    def enrich(self, identifier: str) -> dict[str, Any]:
        return self._http.post(f"{self._path}/{quote(identifier, safe='')}/enrich")


class AsyncThreatActors(AsyncResource):
    _path = "/actors"

    async def list(
        self,
        *,
        offset: int = 0,
        limit: int = 100,
        sort: str | None = None,
        order: str | None = None,
        filter: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        return await self._list(
            offset=offset,
            limit=limit,
            sort=sort,
            order=order,
            filter=filter,
            **kwargs,
        )

    async def trending(
        self, *, period: TrendingPeriod = "7d", **kwargs: Any
    ) -> PaginatedResponse:
        return await self.list(sort=f"trending_{period}", **kwargs)

    async def detections(
        self, identifier: str, *, offset: int = 0, limit: int = 100,
        kind: str | None = None, **kwargs: Any,
    ) -> PaginatedResponse:
        data = await self._sub(
            identifier, "detections",
            params={"offset": offset, "limit": limit, "kind": kind, **kwargs},
        )
        return _parse_paginated(data)

    async def get(
        self,
        identifier: str,
        *,
        require_unique: bool | None = None,
        scope: IntelScope | None = None,
    ) -> dict[str, Any]:
        return await self._get(
            identifier, params={"require_unique": require_unique, "scope": scope}
        )

    async def resolve(
        self, identifier: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/resolve",
            params={"identifier": identifier, "scope": scope},
        )

    async def attack_pattern_evidence(
        self, evidence_uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/evidence/attack_patterns/{quote(evidence_uuid, safe='')}",
            params={"scope": scope},
        )

    async def exploitation_evidence(
        self, evidence_uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{self._path}/evidence/exploitations/{quote(evidence_uuid, safe='')}",
            params={"scope": scope},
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

    async def breaches(self, identifier: str, **kwargs: Any) -> PaginatedResponse:
        data = await self._sub(identifier, "breaches", params=kwargs)
        return _parse_paginated(data)

    async def breaches_overview(
        self, identifier: str, **kwargs: Any
    ) -> PaginatedResponse:
        data = await self._sub(identifier, "breaches/overview", params=kwargs)
        return _parse_paginated(data)

    async def similar(
        self,
        identifier: str,
        *,
        threshold: float = -1.0,
        offset: int = 0,
        limit: int = 10,
        **kwargs: Any,
    ) -> PaginatedResponse:
        data = await self._sub(
            identifier,
            "similar",
            params={
                "threshold": threshold,
                "offset": offset,
                "limit": limit,
                **kwargs,
            },
        )
        return _parse_paginated(data)

    async def mentions(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "mentions", params=kwargs)

    async def observables(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "observables", params=kwargs)

    async def attack_patterns(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "attack_patterns", params=kwargs)

    async def attack_patterns_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "attack_patterns/overview", params=kwargs)

    async def exploitations(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "exploitations", params=kwargs)

    async def exploitations_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "exploitations/overview", params=kwargs)

    async def malware(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "malware", params=kwargs)

    async def malware_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "malware/overview", params=kwargs)

    async def source_geographies(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._sub(identifier, "source-geographies", params=params)
        return _parse_paginated(data)

    async def source_geographies_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "source-geographies/overview", params=kwargs)

    async def target_geographies(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._sub(identifier, "target-geographies", params=params)
        return _parse_paginated(data)

    async def target_geographies_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "target-geographies/overview", params=kwargs)

    async def target_industries(
        self,
        identifier: str,
        *,
        offset: int = 0,
        limit: int = 50,
        sort: str | None = None,
        order: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> PaginatedResponse:
        params = {
            "offset": offset,
            "limit": limit,
            "sort": sort,
            "order": order,
            "type": type,
            **kwargs,
        }
        params = {k: v for k, v in params.items() if v is not None}
        data = await self._sub(identifier, "target-industries", params=params)
        return _parse_paginated(data)

    async def target_industries_overview(self, identifier: str, **kwargs: Any) -> Any:
        return await self._sub(identifier, "target-industries/overview", params=kwargs)

    async def delete(self, identifier: str) -> Any:
        return await self._delete(identifier)

    async def enrich(self, identifier: str) -> dict[str, Any]:
        return await self._http.post(
            f"{self._path}/{quote(identifier, safe='')}/enrich"
        )
