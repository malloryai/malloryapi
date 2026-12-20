"""scope is forwarded only when the caller sets it."""

import pytest

SCOPED = [
    ("vulnerabilities", "get", ("CVE-2024-3400",)),
    ("vulnerable_configurations", "get", ("vtpc-1",)),
    ("vulnerable_configurations", "by_vulnerability", ("vuln-1",)),
    ("vulnerable_configurations", "by_configuration", ("config-1",)),
    ("advisories", "get", ("adv-1",)),
    ("advisories", "sources", ()),
    ("weaknesses", "get", ("CWE-79",)),
    ("detections", "get", ("det-1",)),
    ("detections", "revisions", ("det-1",)),
    ("detections", "content", ("det-1",)),
    ("detections", "download", ("det-1",)),
    ("exploits", "get", ("exp-1",)),
    ("exploitations", "get", ("expl-1",)),
]


@pytest.mark.parametrize("resource,method,args", SCOPED)
async def test_scope_forwarded_when_set(sdk, resource, method, args):
    fn = getattr(getattr(sdk.client, resource), method)

    sdk.respond(json={"data": [], "total": 0})
    await sdk.call(fn, *args)
    assert "scope" not in sdk.requests[-1].url.params

    sdk.respond(json={"data": [], "total": 0})
    await sdk.call(fn, *args, scope="tenant")
    assert sdk.requests[-1].url.params["scope"] == "tenant"
