"""Read-only smoke test of one call per new resource group against production.

Run: MALLORY_API_KEY=... python scripts/smoke_live.py
Never add mutating calls here.
"""

from __future__ import annotations

import sys

from malloryapi import APIError, MalloryApi

CHECKS = [
    (
        "vulnerabilities.get scope",
        lambda c: c.vulnerabilities.get("CVE-2024-3400", scope="global"),
    ),
    ("threat_actors.resolve", lambda c: c.threat_actors.resolve("APT28")),
    ("attack_patterns.matrix", lambda c: c.attack_patterns.matrix()),
    ("defense_patterns.list", lambda c: c.defense_patterns.list(limit=1)),
    ("distro_packages.list", lambda c: c.distro_packages.list(limit=1)),
    ("packages.openssf_license", lambda c: c.packages.openssf_license()),
    ("assets.list", lambda c: c.assets.list(limit=1)),
    ("assets.tables", lambda c: c.assets.tables()),
    ("ingest_files.formats", lambda c: c.ingest_files.formats()),
    (
        "ingest_files.format_example",
        lambda c: c.ingest_files.format_example("trivy_json_v2"),
    ),
    ("saved_searches.schema", lambda c: c.saved_searches.schema()),
    ("selection.fields", lambda c: c.selection.fields("observable")),
    ("issues.list", lambda c: c.issues.list(limit=1)),
    ("finding_definitions.summary", lambda c: c.finding_definitions.summary()),
]


def main() -> int:
    failures = 0
    with MalloryApi() as client:
        for name, call in CHECKS:
            try:
                call(client)
                print(f"ok    {name}")
            except APIError as exc:
                failures += 1
                print(f"FAIL  {name}: {exc}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
