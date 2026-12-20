import json


async def test_statistics_escapes_source(sdk):
    sdk.respond(json={})
    await sdk.call(sdk.client.sources.statistics, "feed/one")
    assert sdk.requests[-1].url.raw_path.decode() == (
        "/v1/sources/feed%2Fone/statistics"
    )


async def test_upload_then_import_flow_routes(sdk):
    sdk.respond(json={"upload_uuid": "u1", "upload_url": "https://s3.example/x"})
    await sdk.call(
        sdk.client.sources.create_upload,
        "s1",
        {"filename": "trivy.json", "size_bytes": 10},
    )
    assert sdk.requests[-1].url.path == "/v1/sources/s1/uploads"
    assert json.loads(sdk.requests[-1].content)["filename"] == "trivy.json"

    sdk.respond(json={})
    await sdk.call(sdk.client.sources.complete_upload, "s1", "u1")
    assert sdk.requests[-1].url.path == "/v1/sources/s1/uploads/u1/complete"

    sdk.respond(json={"uuid": "i1"}, status_code=202)
    await sdk.call(
        sdk.client.sources.submit_import,
        "s1",
        {"expected_version": 3, "upload_uuid": "u1"},
    )
    request = sdk.requests[-1]
    assert (request.method, request.url.path) == ("POST", "/v1/sources/s1/imports")


async def test_cancel_import_sends_expected_version(sdk):
    sdk.respond(json={})
    await sdk.call(
        sdk.client.sources.cancel_import, "s1", "i/1", {"expected_version": 4}
    )
    request = sdk.requests[-1]
    assert request.url.raw_path.decode() == "/v1/sources/s1/imports/i%2F1/cancel"
    assert json.loads(request.content) == {"expected_version": 4}


async def test_format_example_and_schema(sdk):
    sdk.respond(json={"Results": []})
    await sdk.call(sdk.client.ingest_files.format_example, "trivy_json_v2")
    assert sdk.requests[-1].url.path == (
        "/v1/ingest-files/formats/trivy_json_v2/example"
    )

    sdk.respond(json={"type": "object"})
    await sdk.call(sdk.client.ingest_files.format_schema, "grype_json_v1")
    assert sdk.requests[-1].url.path == (
        "/v1/ingest-files/formats/grype_json_v1/schema"
    )
