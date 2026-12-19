"""Focused contracts for asset matches and legacy inventory routes."""

from __future__ import annotations

import json


async def test_asset_match_filters_keep_zero_omit_none_and_preserve_envelope(sdk):
    envelope = {
        "tenant_uuid": "tenant-1",
        "total_count": 1,
        "offset": 3,
        "limit": 7,
        "rows": [
            {
                "uuid": "match-1",
                "entity_type": "vulnerability",
                "entity_uuid": "vulnerability-1",
                "asset_count": 0,
            }
        ],
    }
    sdk.respond(json=envelope)

    result = await sdk.call(
        sdk.client.assets.list_matches,
        offset=3,
        limit=7,
        asset_count=0,
        entity_type__in="vulnerability,product",
        created_at__lt=None,
    )

    request = sdk.requests[-1]
    assert request.url.path == "/v1/assets/matches"
    assert dict(request.url.params) == {
        "sort": "asset_count",
        "order": "desc",
        "offset": "3",
        "limit": "7",
        "asset_count": "0",
        "entity_type__in": "vulnerability,product",
    }
    assert result == envelope


async def test_asset_query_escapes_every_path_segment_and_preserves_payload(sdk):
    query = {
        "columns": ["hostname", "ip_address"],
        "filters": [
            {"column": "hostname", "op": "eq", "value": "host-1"}
        ],
        "order_by": [{"column": "hostname", "direction": "asc"}],
        "page": 0,
        "page_size": 25,
        "include_schema": True,
        "drop_unfilterable_filters": False,
    }
    envelope = {
        "source_table": "plugin/table",
        "columns": [{"name": "hostname", "filterable": True}],
        "rows": [{"hostname": "host-1", "ip_address": "192.0.2.1"}],
        "page": 0,
        "page_size": 25,
        "total": 1,
        "total_is_capped": False,
        "has_more": False,
    }
    sdk.respond(json=envelope)

    result = await sdk.call(
        sdk.client.assets.query_matched_assets,
        "technology/product",
        "entity/one ?",
        "plugin/table",
        query,
    )

    request = sdk.requests[-1]
    assert request.method == "POST"
    assert request.url.raw_path.decode() == (
        "/v1/assets/matches/technology%2Fproduct/entity%2Fone%20%3F/"
        "assets/plugin%2Ftable/query"
    )
    assert json.loads(request.content) == query
    assert result == envelope
