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


def test_cursor_iteration_continues_past_empty_page():
    pages = {
        None: PaginatedResponse(items=[], metadata={"next_cursor": "c2"}),
        "c2": PaginatedResponse(items=[{"n": 2}], metadata={"next_cursor": None}),
    }

    items = list(paginate_cursor_sync(lambda *, limit, cursor: pages[cursor]))

    assert items == [{"n": 2}]


async def test_async_cursor_iteration_stops_on_repeated_cursor():
    calls = []

    async def fetch(*, limit=None, cursor=None):
        calls.append(cursor)
        return PaginatedResponse(items=[], metadata={"next_cursor": "same"})

    items = [item async for item in paginate_cursor_async(fetch)]

    assert items == [] and calls == [None, "same"]


def test_cursor_page_with_null_offset_reports_has_more():
    from malloryapi.resources._base import _parse_paginated

    page = _parse_paginated(
        {"items": [{"n": 1}], "offset": None, "limit": None, "next_cursor": "c2"}
    )

    assert (page.offset, page.limit) == (0, 100)
    assert page.has_more is True


def test_has_more_follows_next_cursor_without_total():
    from malloryapi.resources._base import _parse_paginated

    # merge_requests: up to 50 items, a cursor, no total/offset/limit.
    more = _parse_paginated({"items": [{}] * 50, "next_cursor": "c2"})
    last = _parse_paginated({"items": [{}] * 3, "next_cursor": None})

    assert more.has_more is True
    assert last.has_more is False
