"""Defense patterns resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class DefensePatterns(SyncResource):
    _path = "/defense_patterns"


class AsyncDefensePatterns(AsyncResource):
    _path = "/defense_patterns"
