import json

from malloryapi._types import PaginatedResponse


async def test_actor_resolve_sends_identifier_as_query(sdk):
    sdk.respond(json={"uuid": "actor-1"})
    result = await sdk.call(sdk.client.threat_actors.resolve, "APT 28")
    request = sdk.requests[-1]
    assert request.url.path == "/v1/actors/resolve"
    assert request.url.params["identifier"] == "APT 28"
    assert result == {"uuid": "actor-1"}


async def test_actor_get_require_unique_false_is_sent(sdk):
    sdk.respond(json={"uuid": "actor-1"})
    await sdk.call(sdk.client.threat_actors.get, "apt28", require_unique=False)
    assert sdk.requests[-1].url.params["require_unique"] == "false"


async def test_evidence_paths_escape_uuid(sdk):
    sdk.respond(json={})
    await sdk.call(sdk.client.threat_actors.exploitation_evidence, "e/1")
    assert sdk.requests[-1].url.raw_path.decode() == (
        "/v1/actors/evidence/exploitations/e%2F1"
    )


async def test_reference_create_scope_is_omitted_unless_given(sdk):
    sdk.respond(json={})
    await sdk.call(sdk.client.references.create, ["https://a.example"])
    assert "scope" not in json.loads(sdk.requests[-1].content)

    sdk.respond(json={})
    await sdk.call(
        sdk.client.references.create, ["https://a.example"], scope="global"
    )
    assert json.loads(sdk.requests[-1].content)["scope"] == "global"


async def test_defense_patterns_list_is_paginated(sdk):
    sdk.respond(json={"data": [{"id": "D3-AL"}], "total": 1, "offset": 0, "limit": 100})
    page = await sdk.call(sdk.client.defense_patterns.list)
    assert isinstance(page, PaginatedResponse)
    assert page.items == [{"id": "D3-AL"}]


async def test_similar_attack_patterns_threshold(sdk):
    sdk.respond(json={"data": [], "total": 0})
    await sdk.call(sdk.client.attack_patterns.similar, "T1566", threshold=0.8)
    request = sdk.requests[-1]
    assert request.url.path == "/v1/attack_patterns/T1566/similar"
    assert request.url.params["threshold"] == "0.8"
