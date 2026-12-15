"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for AdvisoryPacket artifacts.

IDs are content-addressed and envelope-bound.
No timestamps, randomness, or environment state are permitted.
"""

from __future__ import annotations

import json
from typing import Dict, Any

from blake3 import blake3


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def compute_advisory_packet_id(packet: Dict[str, Any]) -> str:
    """
    Compute a deterministic advisory_packet_id.

    The ID is derived ONLY from immutable, governance-approved fields:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - determinism_envelope (entire object)
    - retrieval_set_ids (ordered, exact)
    - advisory_sections (content only; order preserved)

    created_timestamp and advisory_packet_id itself are EXCLUDED.
    """

    material = {
        "schema_version": packet["schema_version"],
        "evidence_snapshot_id": packet["evidence_snapshot_id"],
        "policy_snapshot_id": packet["policy_snapshot_id"],
        "determinism_envelope": packet["determinism_envelope"],
        "retrieval_set_ids": packet["retrieval_set_ids"],
        "advisory_sections": _canonicalize_sections(packet["advisory_sections"]),
    }

    canonical_json = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical_json.encode("utf-8"))


def _canonicalize_sections(sections: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    """
    Canonicalize advisory sections for hashing.

    - Order is preserved (intentional)
    - content arrays are preserved
    - No mutation of original packet
    """
    canonical: list[Dict[str, Any]] = []

    for section in sections:
        canonical.append(
            {
                "section_id": section["section_id"],
                "title": section["title"],
                "local_stop_state": section["local_stop_state"],
                "content": _canonicalize_content(section["content"]),
            }
        )

    return canonical


def _canonicalize_content(content: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    canonical: list[Dict[str, Any]] = []

    for block in content:
        entry: Dict[str, Any] = {
            "kind": block["kind"],
            "text": block["text"],
        }

        # citations are optional but deterministic if present
        if "citations" in block:
            entry["citations"] = list(block["citations"])

        canonical.append(entry)

    return canonical
