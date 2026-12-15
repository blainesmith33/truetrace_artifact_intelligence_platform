# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/mislabel_object.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: 44e3abba-bc90-4954-bda1-54db726270cf
Payload ordinal: 21
Original path: src/aletheia_forensis/dupe_mislabel/mislabel_object.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .identity_scope import derive_identity_scope_key
from .ids import blake3_id_from_obj
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_NONE = "NONE"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"

# Stable requirement labels (design allows strings; must be deterministic)
REQ_IDENTITY_RESOLVED = "REQ_IDENTITY_STOP_STATE_RESOLVED"
REQ_PARSE_CONF_HIGH = "REQ_PARSE_CONFIDENCE_HIGH"
REQ_RESOLVED_FIELDS_PRESENT = "REQ_RESOLVED_FIELDS_PRESENT"
REQ_COMPARISON_DETERMINATE = "REQ_COMPARISON_DETERMINATE"


@dataclass(frozen=True)
class ResolvedIdentityView:
    """
    Minimal resolved identity view for Mislabel comparison.
    This is authoritative input derived from the referenced IdentityObject.
    """
    resolved_title: Optional[str]
    resolved_year: Optional[int]
    resolved_cut_descriptor: Optional[str]
    cut_descriptor_id: Optional[str]


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _affirmative_contradiction(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Affirmative contradiction exists if any claimed (non-null) field differs from
    corresponding resolved field (authoritative).
    """
    if claimed_title is not None and resolved.resolved_title is not None:
        if claimed_title != resolved.resolved_title:
            return True

    if claimed_year is not None and resolved.resolved_year is not None:
        if claimed_year != resolved.resolved_year:
            return True

    # Cut descriptor is optional; only compare when both are non-null
    if claimed_cut_descriptor is not None and resolved.resolved_cut_descriptor is not None:
        if claimed_cut_descriptor != resolved.resolved_cut_descriptor:
            return True

    return False


def _exact_match(
    *,
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    resolved: ResolvedIdentityView,
) -> bool:
    """
    Exact match requires all three claimed fields to be present and equal.
    If any claimed field is null, we do NOT treat it as an exact match.
    """
    if claimed_title is None or claimed_year is None or claimed_cut_descriptor is None:
        return False
    if resolved.resolved_title is None or resolved.resolved_year is None or resolved.resolved_cut_descriptor is None:
        return False

    return (
        claimed_title == resolved.resolved_title
        and claimed_year == resolved.resolved_year
        and claimed_cut_descriptor == resolved.resolved_cut_descriptor
    )


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    resolved: Optional[ResolvedIdentityView],
    # policy lineage gate (for identity_scope_key derivation when RESOLVED)
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
    notes: Optional[str] = None,
) -> Dict[str, Any]:
    """
    LOCKED rules enforced:

    - identity_stop_state != RESOLVED ⇒ state=UNKNOWN
    - parse_confidence != HIGH ⇒ state=UNKNOWN
    - affirmative contradiction ⇒ MISLABEL
    - exact match ⇒ NOT_MISLABEL
    - otherwise ⇒ UNKNOWN
    - MISLABEL MUST NOT be emitted without affirmative contradiction.
    """
    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []
    claimed_ev_ids = list(claimed_evidence_ids) if claimed_evidence_ids is not None else []

    # Always include resolved_identity_ref.identity_scope_key field (nullable).
    identity_scope_key: Optional[str] = None

    # Gate 1: identity resolved
    if identity_stop_state != STOP_RESOLVED:
        missing.append(REQ_IDENTITY_RESOLVED)
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    else:
        satisfied.append(REQ_IDENTITY_RESOLVED)

        # Derive scope key (design: only meaningful if RESOLVED)
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=(resolved.cut_descriptor_id if resolved is not None else None),
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        blockers.extend(scope.blockers)

        # Gate 2: parse confidence high
        if parse_confidence != "HIGH":
            missing.append(REQ_PARSE_CONF_HIGH)
            blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
            state = STATE_UNK
        else:
            satisfied.append(REQ_PARSE_CONF_HIGH)

            # Gate 3: resolved fields present (required to compare)
            if (
                resolved is None
                or resolved.resolved_title is None
                or resolved.resolved_year is None
                or resolved.resolved_cut_descriptor is None
            ):
                missing.append(REQ_RESOLVED_FIELDS_PRESENT)
                blockers.append("BLOCKER_RESOLVED_FIELDS_MISSING")
                state = STATE_UNK
            else:
                satisfied.append(REQ_RESOLVED_FIELDS_PRESENT)

                # Decide via locked comparison rules
                exact = _exact_match(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )
                contrad = _affirmative_contradiction(
                    claimed_title=claimed_title,
                    claimed_year=claimed_year,
                    claimed_cut_descriptor=claimed_cut_descriptor,
                    resolved=resolved,
                )

                # MISLABEL must only be emitted on affirmative contradiction
                if contrad:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_MISLABEL
                elif exact:
                    satisfied.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_NOT
                else:
                    # Not exact match, not affirmative contradiction => UNKNOWN
                    missing.append(REQ_COMPARISON_DETERMINATE)
                    state = STATE_UNK

    # Locked rule: state=UNKNOWN ⇒ confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id: Dict[str, Any] = {
        "schema_version": "MislabelObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "file_id": file_id,
        "claimed_identity": {
            "claimed_title": claimed_title,
            "claimed_year": claimed_year,
            "claimed_cut_descriptor": claimed_cut_descriptor,
            "claim_source": claim_source,
            "parse_confidence": parse_confidence,
            "evidence_ids": claimed_ev_ids,
        },
        "resolved_identity_ref": {
            "identity_object_id": identity_object_id,
            "identity_stop_state": identity_stop_state,
            "identity_scope_key": identity_scope_key,
        },
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    if notes is not None:
        core_for_id["notes"] = notes

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj
