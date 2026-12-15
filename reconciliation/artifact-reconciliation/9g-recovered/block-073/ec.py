from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional

from .enums import ECLevel
from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: ECLevel
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Policy is authoritative, but dev harnesses may use minimal PolicySnapshots.

    Accepted locations:
      - policy_snapshot.ec_penalties
      - policy_snapshot["ec_penalties"]

    If missing: return empty penalties (permissive default) so quality snapshot
    can run on minimal policies.

    If present but not a mapping: hard-fail.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        penalties = policy_snapshot.get("ec_penalties")
    else:
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        # Permissive default for minimal policies.
        return {}

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost indicator) using authoritative evidence only.

    Current implementation is minimal:
      - If policy specifies ec_penalties, we apply simple presence-based penalties.
      - If policy does not specify ec_penalties, EC defaults to UNKNOWN with reason.
    """
    penalties = _get_ec_penalties(policy_snapshot)

    # With no penalties configured, we cannot score EC meaningfully.
    if not penalties:
        return ECResult(ec=ECLevel.UNKNOWN, reasons=("ec_penalties_not_configured",))

    # EvidenceObject may be dict-like or object-like. For now, we only check for
    # coarse fields without inference.
    def get_field(name: str) -> Any:
        if isinstance(evidence_object, dict):
            return evidence_object.get(name)
        return getattr(evidence_object, name, None)

    reasons: list[str] = []
    total = 0

    for key, val in penalties.items():
        try:
            weight = int(val)
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be int-like, bad value for '{key}': {val!r}"
            )

        present = get_field(key)
        if present:
            total += weight
            reasons.append(f"penalty:{key}:+{weight}")

    # Minimal bucketing (conservative). You can tune later once policy is richer.
    if total <= 0:
        ec = ECLevel.LOW
    elif total <= 2:
        ec = ECLevel.MEDIUM
    else:
        ec = ECLevel.HIGH

    return ECResult(ec=ec, reasons=tuple(reasons))
