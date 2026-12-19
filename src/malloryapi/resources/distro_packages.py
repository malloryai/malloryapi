"""Distro packages resource."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from malloryapi._types import PaginatedResponse
from malloryapi.resources._base import (
    AsyncResource,
    IntelScope,
    SyncResource,
    _parse_paginated,
)

_BUILDS = "/distro-package-builds"


class DistroPackages(SyncResource):
    _path = "/distro-packages"

    def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return self._list(offset=offset, limit=limit, **kwargs)

    def get(self, uuid: str, *, scope: IntelScope | None = None) -> dict[str, Any]:
        return self._get(uuid, params={"scope": scope})

    def builds(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._sub(
                uuid, "builds", params={"offset": offset, "limit": limit, **kwargs}
            )
        )

    def vulnerabilities(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._sub(
                uuid,
                "vulnerabilities",
                params={"offset": offset, "limit": limit, **kwargs},
            )
        )

    def search(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
        return self._post(f"{self._path}/search", json=data, params=kwargs)

    def build(self, uuid: str, *, scope: IntelScope | None = None) -> dict[str, Any]:
        return self._http.get(
            f"{_BUILDS}/{quote(uuid, safe='')}", params={"scope": scope}
        )

    def build_vulnerabilities(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            self._http.get(
                f"{_BUILDS}/{quote(uuid, safe='')}/vulnerabilities",
                params={"offset": offset, "limit": limit, **kwargs},
            )
        )


class AsyncDistroPackages(AsyncResource):
    _path = "/distro-packages"

    async def list(
        self, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return await self._list(offset=offset, limit=limit, **kwargs)

    async def get(
        self, uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._get(uuid, params={"scope": scope})

    async def builds(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._sub(
                uuid, "builds", params={"offset": offset, "limit": limit, **kwargs}
            )
        )

    async def vulnerabilities(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._sub(
                uuid,
                "vulnerabilities",
                params={"offset": offset, "limit": limit, **kwargs},
            )
        )

    async def search(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]:
        return await self._post(f"{self._path}/search", json=data, params=kwargs)

    async def build(
        self, uuid: str, *, scope: IntelScope | None = None
    ) -> dict[str, Any]:
        return await self._http.get(
            f"{_BUILDS}/{quote(uuid, safe='')}", params={"scope": scope}
        )

    async def build_vulnerabilities(
        self, uuid: str, *, offset: int = 0, limit: int = 100, **kwargs: Any
    ) -> PaginatedResponse:
        return _parse_paginated(
            await self._http.get(
                f"{_BUILDS}/{quote(uuid, safe='')}/vulnerabilities",
                params={"offset": offset, "limit": limit, **kwargs},
            )
        )
