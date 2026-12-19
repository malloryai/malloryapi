import json

from malloryapi import paginate_cursor_sync


async def test_asset_list_surfaces_next_cursor(sdk):
    sdk.respond(
        json={
            "items": [{"uuid": "a1"}],
            "total": 3,
            "limit": 1,
            "offset": 0,
            "next_cursor": "c2",
            "refreshed_at": "2026-12-19T00:00:00Z",
        }
    )
    page = await sdk.call(sdk.client.assets.list, limit=1, where="class = 'host'")
    assert page.items == [{"uuid": "a1"}]
    assert page.metadata["next_cursor"] == "c2"
    assert sdk.requests[-1].url.params["where"] == "class = 'host'"


async def test_by_identifier_maps_python_safe_names(sdk):
    sdk.respond(json={"items": [], "total": 0})
    await sdk.call(
        sdk.client.assets.by_identifier, "hostname", "web-1", asset_class="host"
    )
    params = sdk.requests[-1].url.params
    assert (params["type"], params["value"], params["class"]) == (
        "hostname",
        "web-1",
        "host",
    )


async def test_set_tags_patches_mallory_tags(sdk):
    sdk.respond(json={"uuid": "a/1"})
    await sdk.call(sdk.client.assets.set_tags, "a/1", ["crown-jewel"])
    request = sdk.requests[-1]
    assert (request.method, request.url.raw_path.decode()) == (
        "PATCH",
        "/v1/assets/a%2F1",
    )
    assert json.loads(request.content) == {"mallory_tags": ["crown-jewel"]}


async def test_asset_vulnerabilities_forward_filters(sdk):
    sdk.respond(json={"items": [], "total": 0, "next_cursor": None})
    await sdk.call(sdk.client.assets.vulnerabilities, "a1", kev=True, cvss_min=7)
    request = sdk.requests[-1]
    assert request.url.path == "/v1/assets/a1/vulnerabilities"
    assert (request.url.params["kev"], request.url.params["cvss_min"]) == ("true", "7")


async def test_delete_link_override_returns_none(sdk):
    sdk.respond(status_code=204)
    result = await sdk.call(sdk.client.assets.delete_link_override, "o/1")
    request = sdk.requests[-1]
    assert (request.method, request.url.raw_path.decode()) == (
        "DELETE",
        "/v1/assets/link-overrides/o%2F1",
    )
    assert result is None


async def test_live_catalog_include_columns_false_is_sent(sdk):
    sdk.respond(json={"tables": []})
    await sdk.call(sdk.client.assets.live_catalog, include_columns=False)
    assert sdk.requests[-1].url.params["include_columns"] == "false"


def test_cursor_helper_walks_asset_issues():
    import httpx

    from malloryapi import MalloryApi

    pages = iter(
        [
            {"items": [{"n": 1}], "total": 2, "next_cursor": "c2"},
            {"items": [{"n": 2}], "total": 2, "next_cursor": None},
        ]
    )
    client = MalloryApi(
        api_key="k",
        transport=httpx.MockTransport(lambda r: httpx.Response(200, json=next(pages))),
    )
    items = list(paginate_cursor_sync(client.assets.issues, asset_uuid="a1"))
    assert items == [{"n": 1}, {"n": 2}]
