"""The SDK must match the frozen public schema, except gaps recorded as pending."""

import json
from pathlib import Path

from scripts.check_openapi import DEFAULT_SCHEMA, check_contract

PENDING_DIR = Path(__file__).parent / "fixtures" / "openapi_pending"


def issue_key(issue: str) -> str:
    """Drop client-specific error detail so sync and async issues compare equal."""
    return issue.split(";", 1)[0].strip()


def pending_issues() -> set[str]:
    if not PENDING_DIR.exists():
        return set()
    return {
        line.strip()
        for path in sorted(PENDING_DIR.glob("*.txt"))
        for line in path.read_text().splitlines()
        if line.strip() and not line.startswith("#")
    }


async def test_frozen_public_contract_has_no_unlisted_gaps():
    spec = json.loads(DEFAULT_SCHEMA.read_text())
    pending = pending_issues()
    results = await check_contract(spec)
    assert [result["client"] for result in results] == [
        "MalloryApi",
        "AsyncMalloryApi",
    ]
    for result in results:
        actual = {issue_key(issue) for issue in result["issues"]}
        new = sorted(actual - pending)
        fixed = sorted(pending - actual)
        assert not new, f"{result['client']}: SDK gaps not recorded as pending:\n" + (
            "\n".join(new)
        )
        assert not fixed, (
            f"{result['client']}: fixed gaps still listed in {PENDING_DIR}:\n"
            + "\n".join(fixed)
        )
    if pending:
        return
    operations = [
        operation
        for methods in spec["paths"].values()
        for verb, operation in methods.items()
        if verb in {"get", "post", "put", "patch", "delete"}
    ]
    parameters = [p for op in operations for p in op.get("parameters", [])]
    expected_counts = {
        "operations": len(operations),
        "query_parameters": sum(p["in"] == "query" for p in parameters),
        "path_parameters": sum(p["in"] == "path" for p in parameters),
        "header_parameters": sum(p["in"] == "header" for p in parameters),
        "body_contracts": sum("requestBody" in op for op in operations),
    }
    for result in results:
        assert {key: result[key] for key in expected_counts} == expected_counts
