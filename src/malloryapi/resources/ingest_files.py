"""Ingest files resource."""

from __future__ import annotations

from malloryapi.resources._base import AsyncResource, SyncResource


class IngestFiles(SyncResource):
    _path = "/ingest-files"


class AsyncIngestFiles(AsyncResource):
    _path = "/ingest-files"
