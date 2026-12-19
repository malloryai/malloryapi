"""Issues resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class Issues(SyncResource):
    _path = "/issues"


class AsyncIssues(AsyncResource):
    _path = "/issues"
