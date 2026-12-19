import json


async def test_finding_metrics_maps_from_(sdk):
    sdk.respond(json={"series": []})
    await sdk.call(
        sdk.client.findings.metrics,
        from_="2026-12-01",
        to="2026-12-19",
        interval="day",
    )
    params = sdk.requests[-1].url.params
    assert (params["from"], params["to"], params["interval"]) == (
        "2026-12-01",
        "2026-12-19",
        "day",
    )


async def test_finding_retest_posts(sdk):
    sdk.respond(json={"status": "queued"})
    await sdk.call(sdk.client.findings.retest, "f/1")
    request = sdk.requests[-1]
    assert (request.method, request.url.raw_path.decode()) == (
        "POST",
        "/v1/findings/f%2F1/retest",
    )


async def test_observable_export_returns_raw_bytes(sdk):
    sdk.respond(content=b'{"value":"1.2.3.4"}\n')
    data = await sdk.call(
        sdk.client.observables.export,
        tag=["c2", "beacon"],
        format="jsonl",
        if_none_match='"etag-1"',
    )
    request = sdk.requests[-1]
    assert data == b'{"value":"1.2.3.4"}\n'
    assert request.url.params.get_list("tag") == ["c2", "beacon"]
    assert request.headers["If-None-Match"] == '"etag-1"'


async def test_bulk_tag_body(sdk):
    sdk.respond(json={"updated": 2})
    body = {"add": ["c2"], "selection": {"uuids": ["o1", "o2"]}}
    await sdk.call(sdk.client.observables.bulk_tag, body)
    assert json.loads(sdk.requests[-1].content) == body


async def test_replace_tags_tag_match(sdk):
    sdk.respond(json={})
    await sdk.call(sdk.client.observables.replace_tags, "o1", ["x"], tag_match="exact")
    request = sdk.requests[-1]
    assert request.url.params["tag_match"] == "exact"
    assert json.loads(request.content) == {"tags": ["x"]}
