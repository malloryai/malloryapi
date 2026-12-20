"""Auto-pagination iterators for sync and async usage."""

from __future__ import annotations

from typing import Any, AsyncIterator, Callable, Iterator


def paginate_sync(
    fetch: Callable[..., Any],
    limit: int = 100,
    **kwargs: Any,
) -> Iterator[dict[str, Any]]:
    """Yield all items across pages synchronously.

    Usage::

        for vuln in paginate_sync(client.vulnerabilities.list, limit=50):
            print(vuln["cve_id"])
    """
    if limit <= 0:
        raise ValueError("limit must be positive")
    offset = 0
    while True:
        page = fetch(offset=offset, limit=limit, **kwargs)
        items = page.items if hasattr(page, "items") else page
        if not items:
            break
        yield from items
        offset += limit
        if not page.has_more:
            break


async def paginate_async(
    fetch: Callable[..., Any],
    limit: int = 100,
    **kwargs: Any,
) -> AsyncIterator[dict[str, Any]]:
    """Yield all items across pages asynchronously.

    Usage::

        async for vuln in paginate_async(
            client.vulnerabilities.list, limit=50
        ):
            print(vuln["cve_id"])
    """
    if limit <= 0:
        raise ValueError("limit must be positive")
    offset = 0
    while True:
        page = await fetch(offset=offset, limit=limit, **kwargs)
        items = page.items if hasattr(page, "items") else page
        if not items:
            break
        for item in items:
            yield item
        offset += limit
        if not page.has_more:
            break


def paginate_cursor_sync(
    fetch: Callable[..., Any], limit: int | None = None, **kwargs: Any
) -> Iterator[dict[str, Any]]:
    """Yield all items from a cursor-paginated endpoint (``next_cursor``).

    Usage::

        for issue in paginate_cursor_sync(client.assets.issues, asset_uuid=uuid):
            print(issue["name"])
    """
    cursor = None
    while True:
        page = fetch(limit=limit, cursor=cursor, **kwargs)
        yield from page.items
        # An empty page may still carry a cursor; stop only when the cursor is
        # absent or repeats (which would otherwise loop forever).
        next_cursor = page.metadata.get("next_cursor")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor


async def paginate_cursor_async(
    fetch: Callable[..., Any], limit: int | None = None, **kwargs: Any
) -> AsyncIterator[dict[str, Any]]:
    """Async variant of :func:`paginate_cursor_sync`."""
    cursor = None
    while True:
        page = await fetch(limit=limit, cursor=cursor, **kwargs)
        for item in page.items:
            yield item
        next_cursor = page.metadata.get("next_cursor")
        if not next_cursor or next_cursor == cursor:
            break
        cursor = next_cursor
