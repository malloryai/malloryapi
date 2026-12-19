"""Cursor-paginated endpoints iterate until next_cursor is empty."""

from malloryapi import paginate_cursor_async, paginate_cursor_sync
from malloryapi._types import PaginatedResponse


def _pages():
    return {
        None: PaginatedResponse(items=[{"n": 1}], metadata={"next_cursor": "c2"}),
        "c2": PaginatedResponse(items=[{"n": 2}], metadata={"next_cursor": None}),
    }


def test_sync_cursor_iteration_follows_next_cursor():
    pages, seen = _pages(), []

    def fetch(*, limit=None, cursor=None, asset_uuid):
        seen.append((asset_uuid, limit, cursor))
        return pages[cursor]

    items = list(paginate_cursor_sync(fetch, limit=1, asset_uuid="a-1"))

    assert items == [{"n": 1}, {"n": 2}]
    assert seen == [("a-1", 1, None), ("a-1", 1, "c2")]


async def test_async_cursor_iteration_follows_next_cursor():
    pages = _pages()

    async def fetch(*, limit=None, cursor=None):
        return pages[cursor]

    items = [item async for item in paginate_cursor_async(fetch)]

    assert items == [{"n": 1}, {"n": 2}]


async def test_get_bytes_forwards_extra_headers(sdk):
    sdk.respond(content=b"x")
    await sdk.call(
        sdk.client._http.get_bytes, "/observables/export",
        headers={"If-None-Match": '"etag-1"'},
    )
    request = sdk.requests[-1]
    assert request.headers["If-None-Match"] == '"etag-1"'
    assert request.headers["Accept"] == "*/*"


async def test_get_sends_scope_only_when_given(sdk):
    sdk.respond(json={"uuid": "v"})
    await sdk.call(sdk.client.vulnerabilities._get, "CVE-1", params={"scope": None})
    assert "scope" not in sdk.requests[-1].url.params

    sdk.respond(json={"uuid": "v"})
    await sdk.call(sdk.client.vulnerabilities._get, "CVE-1", params={"scope": "tenant"})
    assert sdk.requests[-1].url.params["scope"] == "tenant"
