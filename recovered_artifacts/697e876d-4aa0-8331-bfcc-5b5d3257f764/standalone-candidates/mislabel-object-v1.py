# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/mislabel_object.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: 4014fdb6-835f-4d34-859d-99801078d844
Payload ordinal: 20
Original path: src/aletheia_forensis/dupe_mislabel/mislabel_object.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .identity_scope import derive_identity_scope_key
from .validate import validate_artifact

STOP_RESOLVED = "RESOLVED"

STATE_MISLABEL = "MISLABEL"
STATE_NOT = "NOT_MISLABEL"
STATE_UNK = "UNKNOWN"

CONF_NONE = "NONE"
CONF_HIGH = "HIGH"

STOP_STATE_RESOLVED = "RESOLVED"
STOP_STATE_UNKNOWN = "UNKNOWN"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def build_mislabel_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_id: str,
    # claimed identity (descriptive; but used only for comparison + display)
    claimed_title: Optional[str],
    claimed_year: Optional[int],
    claimed_cut_descriptor: Optional[str],
    claim_source: str,
    parse_confidence: str,
    claimed_evidence_ids: Optional[Sequence[str]] = None,
    # resolved identity ref (authoritative)
    identity_object_id: Optional[str],
    identity_stop_state: str,
    # identity scope components (only meaningful if RESOLVED)
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
    # artifact-level evidence link
    evidence_ids: Optional[Sequence[str]] = None,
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

    identity_scope_key = None
    if identity_stop_state == STOP_RESOLVED:
        scope = derive_identity_scope_key(
            identity_stop_state_a=STOP_RESOLVED,
            identity_stop_state_b=STOP_RESOLVED,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        identity_scope_key = scope.identity_scope_key
        # Note: MislabelObject schema wants identity_scope_key if RESOLVED (nullable allowed),
        # but the design text says "(if RESOLVED)" meaning present; null is allowed by schema.

    # Gating rules
    if identity_stop_state != STOP_RESOLVED:
        blockers.append("BLOCKER_IDENTITY_NOT_RESOLVED")
        state = STATE_UNK
    elif parse_confidence != "HIGH":
        blockers.append("BLOCKER_PARSE_CONFIDENCE_NOT_HIGH")
        state = STATE_UNK
    else:
        # Comparison: we cannot infer; we only use explicit equality/contradiction.
        # "Exact match" means all non-null claimed fields match corresponding resolved fields.
        # But we do NOT have resolved title/year/cut values here; the authoritative identity
        # is referenced by identity_object_id. Therefore, comparison must be performed by
        # the caller who has those resolved values.

        # To obey the locked spec without invention, we require caller-provided comparison result.
        raise ValueError(
            "MislabelObject builder requires caller-provided comparison result "
            "(exact_match / affirmative_contradiction) per locked design; "
            "do not infer from references here."
        )

    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH
    stop_state = STOP_STATE_UNKNOWN if state == STATE_UNK else STOP_STATE_RESOLVED

    core_for_id = {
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

    mislabel_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["mislabel_object_id"] = mislabel_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    validate_artifact(obj)
    return obj
