# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/duplicate_object.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: caa47c1e-5cf9-402e-98f6-a013fb2eb59b
Payload ordinal: 64
Original path: src/aletheia_forensis/dupe_mislabel/duplicate_object.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .ids import blake3_id_from_obj
from .validate import validate_artifact


# ─────────────────────────────────────────────
# Locked enums (as strings)
# ─────────────────────────────────────────────

TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_LOW = "LOW"
CONF_NONE = "NONE"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"


# ─────────────────────────────────────────────
# Requirement labels (design does not define strings; labels must be stable)
# ─────────────────────────────────────────────

REQ_T1_HASH_A = "REQ_TIER1_FILE_HASH_A_PRESENT"
REQ_T1_HASH_B = "REQ_TIER1_FILE_HASH_B_PRESENT"

REQ_T2_VHASH_A = "REQ_TIER2_VIDEO_HASH_A_PRESENT"
REQ_T2_VHASH_B = "REQ_TIER2_VIDEO_HASH_B_PRESENT"
REQ_T2_AHASH_A = "REQ_TIER2_AUDIO_HASH_A_PRESENT"
REQ_T2_AHASH_B = "REQ_TIER2_AUDIO_HASH_B_PRESENT"

REQ_T3_ID_RESOLVED = "REQ_TIER3_IDENTITY_RESOLVED_BOTH"
REQ_T3_SAME_CANON = "REQ_TIER3_SAME_CANONICAL_IDENTITY"
REQ_T3_NO_CONFLICT = "REQ_TIER3_NO_AUTHORITATIVE_CONFLICTS"
REQ_T3_RUNTIME_TOL = "REQ_TIER3_RUNTIME_WITHIN_TOLERANCE"
REQ_T3_SIGNALS = "REQ_TIER3_INDEPENDENT_SIGNALS_MET"


# ─────────────────────────────────────────────
# Tier 3 input contract (no heuristics; caller provides policy-evaluated booleans)
# ─────────────────────────────────────────────

@dataclass(frozen=True)
class Tier3Inputs:
    """
    Tier 3 requires ALL of:
      - identity stop-state = RESOLVED for both files
      - same canonical identity (title/year/cut)
      - no authoritative conflicts
      - runtime within policy-defined tolerance
      - N independent local signals (policy-defined), from distinct classes

    This builder does NOT invent those signals or policies.
    It only consumes already-evaluated booleans.
    """
    identity_resolved_both: bool
    same_canonical_identity: bool
    no_authoritative_conflicts: bool
    runtime_within_tolerance: bool
    independent_signals_met: bool


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


def derive_identity_scope(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> Tuple[Optional[str], str, List[str]]:
    """
    Implements the locked IdentityScopeKey validity rules.

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED (for the pair)
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden (enforced in build)
      - quality consumption forbidden (later)
      - outputs MUST be UNKNOWN with blockers (enforced in Tier 3 path)
    """
    blockers: List[str] = []

    if not policy_lineage_compatible:
        return (None, SCOPE_INV_POL, ["BLOCKER_SCOPE_POLICY_MISMATCH"])

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"])

    if not identity_object_id:
        return (None, SCOPE_INV_ID, ["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"])

    if not cut_descriptor_id:
        return (None, SCOPE_INV_CUT, ["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"])

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return (scope_key, SCOPE_VALID, blockers)


def build_duplicate_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_a_id: str,
    file_b_id: str,
    tier: str,
    # Tier 1 evidence (authoritative)
    file_hash_a: Optional[str] = None,
    file_hash_b: Optional[str] = None,
    # Tier 2 evidence (authoritative)
    video_stream_hash_a: Optional[str] = None,
    video_stream_hash_b: Optional[str] = None,
    audio_stream_hash_a: Optional[str] = None,
    audio_stream_hash_b: Optional[str] = None,
    # Tier 3 gating + evaluated requirements
    tier3: Optional[Tier3Inputs] = None,
    identity_stop_state_a: str = STOP_UNKNOWN,
    identity_stop_state_b: str = STOP_UNKNOWN,
    identity_object_id: Optional[str] = None,
    cut_descriptor_id: Optional[str] = None,
    policy_lineage_compatible: bool = True,
    # Evidence linkage (authoritative IDs only)
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Deterministic DuplicateObject builder.

    Locked rules enforced:
    - Any requirement not satisfied MUST appear in missing or failed.
    - failed[] ⇒ state=UNKNOWN (we do not implement any policy "difference-determiner" here)
    - state=UNKNOWN ⇒ confidence=NONE
    - Absence of evidence MUST NOT yield NOT_DUPLICATE.
    - Tier 3: missing/failed ⇒ UNKNOWN, never NOT_DUPLICATE.
    """
    if tier not in (TIER_1, TIER_2, TIER_3):
        raise ValueError(f"Unsupported tier: {tier}")

    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []

    ev_ids = list(evidence_ids) if evidence_ids is not None else []

    fa, fb = _sorted_pair(file_a_id, file_b_id)

    # identity_scope is always present in schema
    # For Tier 1/2, scope is not used for gating; we still emit a consistent structure.
    identity_scope_key: Optional[str] = None
    identity_scope_status: str = SCOPE_VALID

    if tier == TIER_3:
        identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
            identity_stop_state_a=identity_stop_state_a,
            identity_stop_state_b=identity_stop_state_b,
            identity_object_id=identity_object_id,
            cut_descriptor_id=cut_descriptor_id,
            policy_lineage_compatible=policy_lineage_compatible,
        )
        blockers.extend(scope_blockers)

    # Decide per tier
    state = STATE_UNK

    if tier == TIER_1:
        if file_hash_a is None:
            missing.append(REQ_T1_HASH_A)
        else:
            satisfied.append(REQ_T1_HASH_A)

        if file_hash_b is None:
            missing.append(REQ_T1_HASH_B)
        else:
            satisfied.append(REQ_T1_HASH_B)

        if not missing and not failed:
            state = STATE_DUP if file_hash_a == file_hash_b else STATE_NOT

    elif tier == TIER_2:
        for val, req in [
            (video_stream_hash_a, REQ_T2_VHASH_A),
            (video_stream_hash_b, REQ_T2_VHASH_B),
            (audio_stream_hash_a, REQ_T2_AHASH_A),
            (audio_stream_hash_b, REQ_T2_AHASH_B),
        ]:
            if val is None:
                missing.append(req)
            else:
                satisfied.append(req)

        if not missing and not failed:
            same_video = (video_stream_hash_a == video_stream_hash_b)
            same_audio = (audio_stream_hash_a == audio_stream_hash_b)
            state = STATE_DUP if (same_video and same_audio) else STATE_NOT

    else:  # tier == TIER_3
        # Tier 3 is forbidden if scope invalid; must produce UNKNOWN with blockers.
        if identity_scope_status != SCOPE_VALID:
            missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            # state remains UNKNOWN
        else:
            if tier3 is None:
                missing.extend([REQ_T3_ID_RESOLVED, REQ_T3_SAME_CANON, REQ_T3_NO_CONFLICT, REQ_T3_RUNTIME_TOL, REQ_T3_SIGNALS])
            else:
                # Each Tier 3 requirement must be satisfied or missing/failed.
                # We do not have a "failed" notion for these booleans here; caller must map hard failures
                # to "failed" in a future extension. In this step, false => missing.
                if tier3.identity_resolved_both:
                    satisfied.append(REQ_T3_ID_RESOLVED)
                else:
                    missing.append(REQ_T3_ID_RESOLVED)

                if tier3.same_canonical_identity:
                    satisfied.append(REQ_T3_SAME_CANON)
                else:
                    missing.append(REQ_T3_SAME_CANON)

                if tier3.no_authoritative_conflicts:
                    satisfied.append(REQ_T3_NO_CONFLICT)
                else:
                    missing.append(REQ_T3_NO_CONFLICT)

                if tier3.runtime_within_tolerance:
                    satisfied.append(REQ_T3_RUNTIME_TOL)
                else:
                    missing.append(REQ_T3_RUNTIME_TOL)

                if tier3.independent_signals_met:
                    satisfied.append(REQ_T3_SIGNALS)
                else:
                    missing.append(REQ_T3_SIGNALS)

                # Tier 3: if any requirement missing/failed -> UNKNOWN (never NOT_DUPLICATE)
                if not missing and not failed:
                    state = STATE_DUP

    # Locked rule: failed[] => UNKNOWN (we do not implement any policy exception here)
    if failed:
        state = STATE_UNK

    # Locked rule: absence of evidence MUST NOT yield NOT_DUPLICATE
    # This is already enforced: state becomes NOT_DUPLICATE only when requirements are satisfied.

    # Locked rule: state=UNKNOWN => confidence=NONE
    confidence = CONF_NONE if state == STATE_UNK else CONF_HIGH

    # Stop-state compliance (locked list exists; mapping is deterministic here)
    stop_state = STOP_UNKNOWN if state == STATE_UNK else STOP_RESOLVED

    # Build artifact core (exclude timestamp from ID material to preserve determinism)
    core_for_id = {
        "schema_version": "DuplicateObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "files": {"file_a_id": fa, "file_b_id": fb},
        "tier": tier,
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    duplicate_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["duplicate_object_id"] = duplicate_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    # Schema validate
    validate_artifact(obj)
    return obj
