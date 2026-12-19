"""Distro packages resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class DistroPackages(SyncResource):
    _path = "/distro-packages"


class AsyncDistroPackages(AsyncResource):
    _path = "/distro-packages"
