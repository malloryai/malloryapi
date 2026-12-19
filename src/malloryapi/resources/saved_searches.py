"""Saved searches resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class SavedSearches(SyncResource):
    _path = "/saved-searches"


class AsyncSavedSearches(AsyncResource):
    _path = "/saved-searches"
