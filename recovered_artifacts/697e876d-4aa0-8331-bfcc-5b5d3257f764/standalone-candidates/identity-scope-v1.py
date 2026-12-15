# Historical standalone artifact — src/aletheia_forensis/dupe_mislabel/identity_scope.py

Conversation: 4b (697e876d-4aa0-8331-bfcc-5b5d3257f764)
Raw JSON message ID: 4014fdb6-835f-4d34-859d-99801078d844
Payload ordinal: 19
Original path: src/aletheia_forensis/dupe_mislabel/identity_scope.py

Historical versioned candidate. Not current canonical implementation and not executed here.

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple

from .ids import blake3_id_from_obj

STOP_RESOLVED = "RESOLVED"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"


@dataclass(frozen=True)
class IdentityScopeResult:
    identity_scope_key: Optional[str]
    identity_scope_status: str
    blockers: List[str]


def derive_identity_scope_key(
    *,
    identity_stop_state_a: str,
    identity_stop_state_b: str,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> IdentityScopeResult:
    """
    LOCKED (Subsystem 4 Design):

    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)

    Validity:
      - identity stop-state = RESOLVED for both
      - identity_object_id present
      - cut_descriptor_id present
      - policy lineage compatible

    If invalid:
      - Tier 3 forbidden
      - quality consumption forbidden
      - outputs MUST be UNKNOWN with blockers
    """
    if not policy_lineage_compatible:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_POL,
            blockers=["BLOCKER_SCOPE_POLICY_MISMATCH"],
        )

    if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_NOT_RESOLVED"],
        )

    if not identity_object_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_ID,
            blockers=["BLOCKER_SCOPE_IDENTITY_OBJECT_ID_MISSING"],
        )

    if not cut_descriptor_id:
        return IdentityScopeResult(
            identity_scope_key=None,
            identity_scope_status=SCOPE_INV_CUT,
            blockers=["BLOCKER_SCOPE_CUT_DESCRIPTOR_ID_MISSING"],
        )

    scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return IdentityScopeResult(
        identity_scope_key=scope_key,
        identity_scope_status=SCOPE_VALID,
        blockers=[],
    )
