"""Split current contract gaps into one worklist file per parity workstream.

Run: python scripts/openapi_worklist.py
Temporary: deleted in Task 9 of the 2026-12-19 parity plan.
"""

from __future__ import annotations

import asyncio
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.check_openapi import DEFAULT_SCHEMA, check_contract  # noqa: E402

OUT = ROOT / "tests" / "fixtures" / "openapi_pending"
M = r"^Missing operation: \w+ /v1/"
# Order matters: the first matching stream wins (task-5 before task-4).
STREAMS = {
    "task-1-intel-core": [
        r"^(vulnerabilities|vulnerable_configurations|advisories|weaknesses"
        r"|detections|exploits|exploitations)\.",
        M + r"(vulnerabilities|vulnerable_technology_product_configuration_sets"
        r"|technology_product_advisories|weaknesses|detections|exploits"
        r"|exploitations)\b",
    ],
    "task-2-intel-actors": [
        r"^(threat_actors|malware|organizations|breaches|references"
        r"|attack_patterns|defense_patterns)\.",
        M + r"(actors|malware|organizations|breaches|references|attack_patterns"
        r"|defense_patterns)\b",
    ],
    "task-3-software": [
        r"^(products|packages|extensions|distro_packages)\.",
        M + r"(products|packages|extensions|distro-packages"
        r"|distro-package-builds)\b",
    ],
    "task-5-asset-exposure": [
        M + r"assets/(issues|vulnerabilities|products|packages|matches"
        r"|issue-observations)/",
    ],
    "task-4-assets-core": [r"^assets\.", M + r"assets\b"],
    "task-6-ingest": [r"^(sources|ingest_files)\.", M + r"(sources|ingest-files)\b"],
    "task-7-searches-issues": [
        r"^(saved_searches|selection|issues)\.",
        M + r"(saved-searches|selection|issues)\b",
    ],
    "task-8-platform": [
        r"^(findings|finding_definitions|integrations|schedules|observables)\.",
        M + r"(findings|finding_definitions|integrations|schedules|observables)\b",
    ],
}


def bucket(issue: str) -> str | None:
    for name, patterns in STREAMS.items():
        if any(re.search(pattern, issue) for pattern in patterns):
            return name
    return None


def main() -> int:
    spec = json.loads(DEFAULT_SCHEMA.read_text())
    issues = asyncio.run(check_contract(spec))[0]["issues"]
    buckets: dict[str, set[str]] = {name: set() for name in STREAMS}
    unassigned = []
    for issue in issues:
        key = issue.split(";", 1)[0].strip()
        name = bucket(key)
        if name is None:
            unassigned.append(key)
        else:
            buckets[name].add(key)
    if unassigned:
        print("Unassigned gaps (fix in Task 0):", *unassigned, sep="\n  ")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    for name, keys in buckets.items():
        header = f"# Worklist for {name}. Delete this file when the task is done.\n"
        body = "".join(f"{k}\n" for k in sorted(keys))
        (OUT / f"{name}.txt").write_text(header + body)
        print(f"{name}: {len(keys)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
