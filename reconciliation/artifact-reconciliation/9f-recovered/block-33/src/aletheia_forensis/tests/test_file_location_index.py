from __future__ import annotations

from pathlib import Path

from aletheia_forensis.evidence.file_location_index import (
    FileLocationIndex,
    persist_file_location_index,
)


def test_file_location_index_build_and_persist(tmp_path: Path) -> None:
    idx = FileLocationIndex.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
        file_paths={
            "blake3:" + "1" * 64: ["movies/A.mkv"],
            "blake3:" + "2" * 64: ["movies/B.mkv"],
        },
    )

    out = persist_file_location_index(
        evidence_store_root=tmp_path,
        index=idx,
    )
    assert out.exists()

    # Rebuild with different created_utc should NOT violate immutability (core must match).
    idx2 = FileLocationIndex.build(
        evidence_snapshot_id="blake3:" + "a" * 64,
        policy_snapshot_id="blake3:" + "b" * 64,
        toolchain_manifest_id="blake3:" + "c" * 64,
        file_paths={
            "blake3:" + "1" * 64: ["movies/A.mkv"],
            "blake3:" + "2" * 64: ["movies/B.mkv"],
        },
    )
    out2 = persist_file_location_index(
        evidence_store_root=tmp_path,
        index=idx2,
    )
    assert out2 == out
