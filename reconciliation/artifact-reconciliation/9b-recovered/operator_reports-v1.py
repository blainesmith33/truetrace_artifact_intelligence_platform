from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping

from aletheia_forensis.util.canonical_json import canonical_json_bytes


class OperatorReportPersistError(RuntimeError):
    pass


def _atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def persist_doctor_report(
    *,
    evidence_store_root: Path,
    report: Mapping[str, Any],
) -> Path:
    """
    Persist a DoctorReport JSON artifact under:
      <evidence_store_root>/operator_reports/<doctor_report_id>.json

    NOTE:
    - This is intentionally outside operator/ to preserve operator IO-free import boundary.
    - Persistence bytes are canonical JSON for determinism.
    """
    rid = report.get("doctor_report_id")
    if not isinstance(rid, str) or not rid:
        raise OperatorReportPersistError("DoctorReport missing doctor_report_id")

    out_dir = evidence_store_root / "operator_reports"
    out_path = out_dir / f"{rid}.json"

    data = canonical_json_bytes(dict(report)) + b"\n"
    _atomic_write_bytes(out_path, data)
    return out_path
