# Historical test artifact — src/aletheia_forensis/tests/test_evidence_snapshot.py

Conversation: 1b (69793642-8adc-8326-82e6-56d4e22431c8)
Raw JSON message ID: d9f7bf9e-5f37-4a59-9f5b-1bb74ae19ace
Raw fenced payload ordinal: 204
Original path: src/aletheia_forensis/tests/test_evidence_snapshot.py

Historical test payload, not executed in the current repository. Preserve as a versioned candidate.

from pathlib import Path
import tempfile

from aletheia_forensis.provenance.extractor_config import ExtractorConfig
from aletheia_forensis.provenance.extractor_provenance import ExtractorProvenance
from aletheia_forensis.evidence.snapshot import (
    compute_evidence_snapshot_id,
    build_evidence_snapshot_manifest,
    persist_evidence_snapshot,
)


def _fake_blake3(n: str) -> str:
    return "blake3:" + (n * 64)[:64]


def test_evidence_snapshot_id_order_invariant():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    e1 = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash=_fake_blake3("0"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()
    e2 = ExtractorProvenance.from_parts(
        extractor_name="mediainfo",
        extractor_binary_hash=_fake_blake3("1"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()

    files_a = [(_fake_blake3("a"), 10), (_fake_blake3("b"), 20)]
    files_b = list(reversed(files_a))

    m1 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_blake3("p"),
        extractors=[e2, e1],  # reversed on purpose
        files=files_a,
    )
    m2 = build_evidence_snapshot_manifest(
        policy_snapshot_id=_fake_blake3("p"),
        extractors=[e1, e2],
        files=files_b,  # reversed on purpose
    )

    assert compute_evidence_snapshot_id(m1) == compute_evidence_snapshot_id(m2)


def test_evidence_snapshot_persistence_idempotent():
    cfg = ExtractorConfig(schema_version="ExtractorConfigSchema:1", settings={})
    e = ExtractorProvenance.from_parts(
        extractor_name="ffprobe",
        extractor_binary_hash=_fake_blake3("0"),
        extractor_binary_hash_method="executable_bytes",
        extractor_config=cfg,
    ).to_json_obj()

    with tempfile.TemporaryDirectory() as td:
        root_evidence = Path(td) / "evidence_store"
        (root_evidence / "snapshots" / "blake3").mkdir(parents=True, exist_ok=True)

        files = [(_fake_blake3("a"), 10)]
        r1 = persist_evidence_snapshot(
            root_evidence_dir=root_evidence,
            schema_version="EvidenceSnapshotSchema:1",
            policy_snapshot_id=_fake_blake3("p"),
            extractors=[e],
            files=files,
        )
        r2 = persist_evidence_snapshot(
            root_evidence_dir=root_evidence,
            schema_version="EvidenceSnapshotSchema:1",
            policy_snapshot_id=_fake_blake3("p"),
            extractors=[e],
            files=files,
        )

        assert r2.evidence_snapshot_id == r1.evidence_snapshot_id
        assert r2.created_utc == r1.created_utc
        assert r2.stop_state == "RESOLVED"
