"""Selection resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class Selection(SyncResource):
    _path = "/selection"


class AsyncSelection(AsyncResource):
    _path = "/selection"
