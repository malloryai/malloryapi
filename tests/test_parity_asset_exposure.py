import json

import pytest

ASSET_LISTS = [
    ("vulnerability_assets", "/v1/assets/vulnerabilities/x%2F1/assets"),
    ("product_assets", "/v1/assets/products/x%2F1/assets"),
    ("package_assets", "/v1/assets/packages/x%2F1/assets"),
    ("issue_assets", "/v1/assets/issues/x%2F1/assets"),
    ("story_assets", "/v1/assets/matches/story/x%2F1/assets"),
]
TIMELINES = [
    ("vulnerability_timeline", "/v1/assets/vulnerabilities/x%2F1/timeline"),
    ("product_timeline", "/v1/assets/products/x%2F1/timeline"),
    ("package_timeline", "/v1/assets/packages/x%2F1/timeline"),
    ("issue_timeline", "/v1/assets/issues/x%2F1/timeline"),
]


@pytest.mark.parametrize("method,path", ASSET_LISTS)
async def test_entity_asset_lists(sdk, method, path):
    sdk.respond(json={"items": [{"uuid": "a"}], "total": 1, "next_cursor": "n"})
    page = await sdk.call(
        getattr(sdk.client.assets, method), "x/1", asset_class="host", limit=5
    )
    request = sdk.requests[-1]
    assert request.url.raw_path.decode().split("?")[0] == path
    assert request.url.params["class"] == "host"
    assert page.metadata["next_cursor"] == "n"


@pytest.mark.parametrize("method,path", TIMELINES)
async def test_entity_timelines(sdk, method, path):
    sdk.respond(json={"items": [{"day": "2026-12-01", "count": 2}], "total": 1})
    page = await sdk.call(getattr(sdk.client.assets, method), "x/1", days=30)
    request = sdk.requests[-1]
    assert request.url.raw_path.decode().split("?")[0] == path
    assert request.url.params["days"] == "30"
    assert page.items[0]["count"] == 2


async def test_observation_schema(sdk):
    sdk.respond(json={"columns": []})
    await sdk.call(sdk.client.assets.observation_schema, "tbl/1")
    request = sdk.requests[-1]
    assert request.url.raw_path.decode() == (
        "/v1/assets/issue-observations/tbl%2F1/schema"
    )


async def test_query_observations_posts_body(sdk):
    sdk.respond(json={"rows": []})
    query = {"columns": ["host"], "page_size": 10}
    await sdk.call(sdk.client.assets.query_observations, "tbl/1", query)
    request = sdk.requests[-1]
    assert (request.method, request.url.raw_path.decode()) == (
        "POST",
        "/v1/assets/issue-observations/tbl%2F1/query",
    )
    assert json.loads(request.content) == query
