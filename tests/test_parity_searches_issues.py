import json


async def test_saved_search_update_sends_revision(sdk):
    sdk.respond(json={"uuid": "s1", "revision": 3})
    await sdk.call(
        sdk.client.saved_searches.update, "s/1", {"revision": 2, "name": "KEV"}
    )
    request = sdk.requests[-1]
    assert (request.method, request.url.raw_path.decode()) == (
        "PATCH",
        "/v1/saved-searches/s%2F1",
    )
    assert json.loads(request.content) == {"revision": 2, "name": "KEV"}


async def test_saved_search_results_cursor(sdk):
    sdk.respond(json={"data": [{"uuid": "v1"}], "next_cursor": "c2"})
    page = await sdk.call(sdk.client.saved_searches.results, "s1", limit=1)
    assert page.items == [{"uuid": "v1"}]
    assert page.metadata["next_cursor"] == "c2"


async def test_saved_search_delete_returns_none(sdk):
    sdk.respond(status_code=204)
    assert await sdk.call(sdk.client.saved_searches.delete, "s1") is None


async def test_selection_validate(sdk):
    sdk.respond(json={"valid": True})
    body = {"expression": "cvss >= 9", "preview": True}
    await sdk.call(sdk.client.selection.validate, "vulnerability", body)
    request = sdk.requests[-1]
    assert request.url.path == "/v1/selection/vulnerability/validate"
    assert json.loads(request.content) == body


async def test_issues_list_filters(sdk):
    sdk.respond(json={"data": [], "total": 0, "offset": 0, "limit": 100})
    await sdk.call(sdk.client.issues.list, category="misconfiguration")
    assert sdk.requests[-1].url.params["category"] == "misconfiguration"
