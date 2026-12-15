from __future__ import annotations

from typing import Any, Dict, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def compute_actions_digest(*, plan_ids: List[str], dry_run_report: Dict[str, Any]) -> str:
    """
    Digest of everything the approval WOULD authorize.

    Includes:
    - sorted plan_ids
    - DryRunReport.would_happen
    - DryRunReport.cannot_happen
    """
    payload = {
        "plan_ids": sorted(plan_ids),
        "would_happen": dry_run_report.get("would_happen", []),
        "cannot_happen": dry_run_report.get("cannot_happen", []),
    }
    return "blake3:" + blake3_hash(canonical_json_bytes(payload))


def compute_non_actions_digest(*, dry_run_report: Dict[str, Any]) -> str:
    """
    Digest of everything the approval explicitly does NOT authorize.

    Includes:
    - DryRunReport.would_not_happen
    """
    payload = {"would_not_happen": dry_run_report.get("would_not_happen", [])}
    return "blake3:" + blake3_hash(canonical_json_bytes(payload))
