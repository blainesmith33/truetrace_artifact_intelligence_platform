from __future__ import annotations

from typing import Any, Dict, Iterable, List

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.util.canonical_json import canonical_json_bytes


def _sorted_list(val: Iterable[Any]) -> List[Any]:
    """
    Normalize a list-like value for deterministic hashing.

    - Converts to list
    - Sorts if elements are orderable
    - Preserves order for non-orderable elements (but still materializes)
    """
    lst = list(val)
    try:
        return sorted(lst)
    except TypeError:
        # Fallback: keep original order if elements are not comparable
        return lst


def compute_actions_digest(
    *,
    plan_ids: List[str],
    dry_run_report: Dict[str, Any],
) -> str:
    """
    Digest of everything the approval WOULD authorize.

    Includes (deterministic, canonicalized):
    - plan_ids (sorted)
    - DryRunReport.would_happen
    - DryRunReport.cannot_happen
    """
    payload = {
        "plan_ids": _sorted_list(plan_ids),
        "would_happen": dry_run_report.get("would_happen", []),
        "cannot_happen": dry_run_report.get("cannot_happen", []),
    }

    return "blake3:" + blake3_hash(canonical_json_bytes(payload))


def compute_non_actions_digest(
    *,
    dry_run_report: Dict[str, Any],
) -> str:
    """
    Digest of everything the approval explicitly does NOT authorize.

    Includes:
    - DryRunReport.would_not_happen (normalized)
    """
    payload = {
        "would_not_happen": _sorted_list(
            dry_run_report.get("would_not_happen", [])
        ),
    }

    return "blake3:" + blake3_hash(canonical_json_bytes(payload))
