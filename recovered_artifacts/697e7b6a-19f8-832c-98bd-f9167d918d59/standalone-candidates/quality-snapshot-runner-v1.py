# Historical standalone artifact — src/aletheia_forensis/runners/quality_snapshot.py

Conversation: 3c (697e7b6a-19f8-832c-98bd-f9167d918d59)
Raw JSON message ID: a80e2bc7-e91c-4476-a3e2-6575a124a0e0
Payload ordinal: 22
Original path: src/aletheia_forensis/runners/quality_snapshot.py

Versioned historical candidate. Not executed in the current repository and not declared current canonical implementation.

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, List


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    Inputs:
      - policy_snapshot: authoritative policy object
      - evidence_objects: authoritative EvidenceObjects iterable

    Behavior:
      - builds a QualityObject per EvidenceObject (using existing build function)
      - persists each QualityObject using write-once idempotent persistence
      - returns the list of artifact paths

    This runner makes NO decisions beyond calling locked subsystem logic.
    """

    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore

    out: List[Path] = []
    for ev in evidence_objects:
        qo = build_quality_object(policy_snapshot=policy_snapshot, evidence_object=ev)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)
    return out
