"""Entity-centric asset exposure routes (base class of Assets)."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class AssetExposure(SyncResource):
    _path = "/assets"


class AsyncAssetExposure(AsyncResource):
    _path = "/assets"
