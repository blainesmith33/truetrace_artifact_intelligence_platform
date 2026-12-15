# Historical standalone artifact — src/aletheia_forensis/dev_smoke.py

Conversation: 1c (697e207d-a7ec-8331-aa1e-dbd5619a19d1)
Raw JSON message ID: 06da409b-666d-433e-8dc3-19675eb8f3a7
Payload ordinal: 1
Original path: src/aletheia_forensis/dev_smoke.py
Disposition: Replacement smoke runner for the integrated Subsystem 1 flow.

Preserved as historical source. Not executed or declared current canonical implementation.

# src/aletheia_forensis/dev_smoke.py

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
from aletheia_forensis.policy.snapshot_store import PolicySnapshotStore
from aletheia_forensis.evidence.snapshot import EvidenceSnapshot, persist_evidence_snapshot_immutable


def run_smoke(*, project_root: Path) -> None:
    """
    End-to-end smoke for Subsystem 1 without probes.

    Uses only deterministic/minimal artifacts:
      - PolicySnapshot (store handles immutability/idempotency)
      - EvidenceSnapshot (minimal)
      - EvidenceObject (header-only)
      - EvidenceGap (HALT_STRUCTURAL) optional demonstration
    """
    evidence_store_root = project_root / "evidence_store"
    config_root = project_root / "config"

    # --- PolicySnapshot (idempotent)
    policy_store = PolicySnapshotStore(config_root=config_root, evidence_store_root=evidence_store_root)

    # Minimal policy material. Adjust keys ONLY if your PolicySnapshot schema requires different fields.
    policy_material = {
        "schema_version": "1.0",
        "policy_name": "smoke_policy",
        "policy_version": "1",
        "rules": {
            "note": "smoke test minimal policy"
        },
    }
    policy_snapshot = policy_store.persist_policy_snapshot(policy_material)

    # --- EvidenceSnapshot (minimal)
    # Adjust constructor/fields ONLY if your EvidenceSnapshot differs.
    snapshot = EvidenceSnapshot.build_minimal(
        policy_snapshot_id=policy_snapshot.policy_snapshot_id,
    )
    snapshot_path_1 = persist_evidence_snapshot_immutable(
        evidence_store_root=evidence_store_root,
        snapshot=snapshot,
    )
    snapshot_path_2 = persist_evidence_snapshot_immutable(
        evidence_store_root=evidence_store_root,
        snapshot=snapshot,
    )
    assert snapshot_path_1 == snapshot_path_2

    # --- EvidenceObject (header-only)
    ev_obj = EvidenceObject.build(
        evidence_snapshot_id=snapshot.evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot.policy_snapshot_id,
        file_hash="blake3:" + ("0" * 64),
        extractor_binary_hash=snapshot.extractor_binary_hash,
        extractor_config_hash=snapshot.extractor_config_hash,
        file_size=0,
    )
    obj_path_1 = persist_evidence_object_immutable(evidence_store_root=evidence_store_root, obj=ev_obj)
    obj_path_2 = persist_evidence_object_immutable(evidence_store_root=evidence_store_root, obj=ev_obj)
    assert obj_path_1 == obj_path_2

    # --- EvidenceGap (optional)
    gap = EvidenceGap.build(
        evidence_snapshot_id=snapshot.evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot.policy_snapshot_id,
        reason="smoke: deliberate gap example",
    )
    gap_path_1 = persist_evidence_gap_immutable(evidence_store_root=evidence_store_root, gap=gap)
    gap_path_2 = persist_evidence_gap_immutable(evidence_store_root=evidence_store_root, gap=gap)
    assert gap_path_1 == gap_path_2

    print("SMOKE_OK")
    print(f"policy_snapshot_id={policy_snapshot.policy_snapshot_id}")
    print(f"evidence_snapshot_id={snapshot.evidence_snapshot_id}")
    print(f"evidence_object_id={ev_obj.evidence_object_id}")
    print(f"gap_id={gap.gap_id}")
    print(f"snapshot_path={snapshot_path_1}")
    print(f"object_path={obj_path_1}")
    print(f"gap_path={gap_path_1}")


if __name__ == "__main__":
    # repo root is two parents up from this file location when run as module
    project_root = Path(__file__).resolve().parents[2]
    run_smoke(project_root=project_root)
