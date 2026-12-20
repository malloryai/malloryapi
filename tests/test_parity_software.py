import json

from malloryapi._types import PaginatedResponse


async def test_product_resolve_posts_items(sdk):
    sdk.respond(json={"results": []})
    body = {"items": [{"cpe": "cpe:2.3:a:apache:httpd:2.4.1"}]}
    await sdk.call(sdk.client.products.resolve, body)
    request = sdk.requests[-1]
    assert (request.method, request.url.path) == ("POST", "/v1/products/resolve")
    assert json.loads(request.content) == body


async def test_product_configurations_affected_only(sdk):
    sdk.respond(json={"data": [], "total": 0})
    page = await sdk.call(
        sdk.client.products.configurations, "p/1", affected_only=True
    )
    request = sdk.requests[-1]
    assert request.url.raw_path.decode().startswith(
        "/v1/products/p%2F1/configurations"
    )
    assert request.url.params["affected_only"] == "true"
    assert isinstance(page, PaginatedResponse)


async def test_distro_search_sends_query_and_body(sdk):
    sdk.respond(json={"data": []})
    body = {"packages": [{"name": "openssl", "version": "3.0.2"}]}
    await sdk.call(
        sdk.client.distro_packages.search, body, include_evidence=True, limit=5
    )
    request = sdk.requests[-1]
    assert request.url.path == "/v1/distro-packages/search"
    assert request.url.params["include_evidence"] == "true"
    assert request.url.params["limit"] == "5"
    assert json.loads(request.content) == body


async def test_distro_build_routes_live_outside_distro_packages(sdk):
    sdk.respond(json={"uuid": "b"})
    await sdk.call(sdk.client.distro_packages.build, "b/1", scope="global")
    request = sdk.requests[-1]
    assert request.url.raw_path.decode() == (
        "/v1/distro-package-builds/b%2F1?scope=global"
    )

    sdk.respond(json={"data": [{"cve": "CVE-1"}], "total": 1})
    page = await sdk.call(sdk.client.distro_packages.build_vulnerabilities, "b1")
    assert sdk.requests[-1].url.path == (
        "/v1/distro-package-builds/b1/vulnerabilities"
    )
    assert page.items == [{"cve": "CVE-1"}]
