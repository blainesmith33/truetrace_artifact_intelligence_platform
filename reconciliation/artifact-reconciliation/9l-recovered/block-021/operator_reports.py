from __future__ import annotations

import argparse
import json
import os
import sys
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


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.operator_reports",
        description="Persist operator-facing DoctorReport artifacts into evidence_store.",
    )
    sub = p.add_subparsers(dest="cmd")

    p_persist = sub.add_parser("persist", help="Persist a DoctorReport JSON into evidence_store/operator_reports/")
    p_persist.add_argument("--evidence-store-root", required=True, help="Path to evidence_store/")
    p_persist.add_argument(
        "--report-json",
        required=True,
        help="Path to DoctorReport JSON file, or '-' to read from stdin",
    )

    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.cmd:
        parser.print_help(sys.stderr)
        return 2

    try:
        if ns.cmd == "persist":
            evidence_store_root = Path(ns.evidence_store_root)

            if ns.report_json == "-":
                report_obj = json.loads(sys.stdin.read())
            else:
                report_obj = json.loads(Path(ns.report_json).read_text(encoding="utf-8"))

            out_path = persist_doctor_report(
                evidence_store_root=evidence_store_root,
                report=report_obj,
            )
            sys.stdout.write(str(out_path) + "\n")
            return 0

        parser.print_help(sys.stderr)
        return 2

    except FileNotFoundError as e:
        sys.stderr.write(f"{e}\n")
        return 2
    except json.JSONDecodeError as e:
        sys.stderr.write(f"Invalid JSON: {e}\n")
        return 2
    except Exception as e:
        sys.stderr.write(f"ERROR: {e}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
