from __future__ import annotations

import json
from pathlib import Path

from aletheia_forensis.dev_movies_test import main as dev_movies_test_main
from aletheia_forensis.operator.validate import validate_doctor_report_dict


def _write_bytes(p: Path, data: bytes) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def test_dev_movies_test_persists_doctor_report(tmp_path: Path) -> None:
    """
    Regression: dev_movies_test must persist a schema-valid DoctorReport artifact.

    - Uses temp config/evidence roots (no repo mutation)
    - Creates two byte-identical "videos" at different names (duplicate content)
    - Ensures exactly one doctor report is persisted and validates it
    """
    movies_root = tmp_path / "movies"
    config_dir = tmp_path / "config"
    evidence_dir = tmp_path / "evidence_store"

    movies_root.mkdir(parents=True, exist_ok=True)

    # Two duplicates + one unique
    dup_bytes = b"video-bytes-dup-1"
    uniq_bytes = b"video-bytes-uniq-1"

    _write_bytes(movies_root / "A.mkv", dup_bytes)
    _write_bytes(movies_root / "B.mkv", dup_bytes)
    _write_bytes(movies_root / "C.mp4", uniq_bytes)

    dev_movies_test_main(
        [
            "--config-dir",
            str(config_dir),
            "--evidence-dir",
            str(evidence_dir),
            str(movies_root),
        ]
    )

    report_dir = evidence_dir / "operator_reports"
    assert report_dir.exists()

    reports = sorted(report_dir.glob("dr_*.json"))
    assert len(reports) == 1

    obj = json.loads(reports[0].read_text(encoding="utf-8"))
    validate_doctor_report_dict(obj)

    # Must be a duplicate finding OR a structural halt if something is badly wrong.
    codes = {f["finding_code"] for f in obj.get("findings", [])}
    assert "DUPLICATE_CONTENT" in codes or "DUPLICATE_CONTENT_REF_MISSING" in codes

    # Ensure authoritative refs are not path-like (governance).
    for f in obj.get("findings", []):
        for r in f.get("authoritative_refs", []):
            assert "/" not in r and "\\" not in r
