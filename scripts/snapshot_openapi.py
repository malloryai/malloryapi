"""Write a compact, deterministic snapshot of the public OpenAPI schema.

Run: python scripts/snapshot_openapi.py [--source URL_OR_PATH] [--out PATH]
Only prose metadata (description, summary, example, examples) is dropped. Every
key inside a schema's ``properties`` map is kept, even one named "description",
and instance values under ``const``, ``enum`` and ``default`` are kept verbatim.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import httpx

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = "https://api.mallory.ai/openapi.json"
DEFAULT_OUT = ROOT / "tests" / "fixtures" / "openapi_contract.json"
METADATA = {"description", "summary", "example", "examples"}
# Keywords whose values are instance data, not schema; copied unchanged.
INSTANCE_VALUES = {"const", "enum", "default"}


def compact(node: Any, *, field_map: bool = False) -> Any:
    if isinstance(node, dict):
        return {
            key: (
                value
                if key in INSTANCE_VALUES and not field_map
                else compact(value, field_map=key == "properties" and not field_map)
            )
            for key, value in node.items()
            if field_map or key not in METADATA
        }
    if isinstance(node, list):
        return [compact(value) for value in node]
    return node


def load(source: str) -> dict:
    if source.startswith(("http://", "https://")):
        response = httpx.get(source, timeout=60)
        response.raise_for_status()
        return response.json()
    return json.loads(Path(source).read_text())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=DEFAULT_SOURCE)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    spec = compact(load(args.source))
    args.out.write_text(
        json.dumps(spec, sort_keys=True, separators=(",", ":")) + "\n"
    )
    print(f"wrote {args.out} ({len(spec['paths'])} paths)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
