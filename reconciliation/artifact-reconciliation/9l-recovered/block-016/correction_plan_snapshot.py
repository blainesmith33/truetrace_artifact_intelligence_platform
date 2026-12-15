# src/aletheia_forensis/runners/correction_plan_snapshot.py

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.dupe_mislabel.validate import validate_artifact


def _plans_root(evidence_store_root: Path) -> Path:
    return evidence_store_root / "plans" / "correction_plans" / "blake3"


def _write_json_atomic(path: Path, obj: Dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True), encoding="utf-8")
    tmp.replace(path)


def persist_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    correction_plan: Dict[str, Any],
) -> Path:
    validate_artifact(correction_plan)

    plan_id = correction_plan["plan_id"]
    out_dir = _plans_root(evidence_store_root)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{plan_id.replace(':', '_')}.json"
    _write_json_atomic(out_path, correction_plan)
    return out_path


def load_correction_plan_snapshot(
    *,
    evidence_store_root: Path,
    plan_id: str,
) -> Dict[str, Any]:
    path = _plans_root(evidence_store_root) / f"{plan_id.replace(':', '_')}.json"
    if not path.exists():
        raise FileNotFoundError(f"CorrectionPlan not found: {path}")

    obj = json.loads(path.read_text("utf-8"))
    validate_artifact(obj)
    return obj


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_plan_snapshot",
        description="Persist/load CorrectionPlan snapshots in evidence_store.",
    )
    sub = p.add_subparsers(dest="cmd")

    p_persist = sub.add_parser("persist", help="Persist a CorrectionPlan JSON into evidence_store")
    p_persist.add_argument("--evidence-store-root", required=True, help="Path to evidence_store/")
    p_persist.add_argument(
        "--plan-json",
        required=True,
        help="Path to CorrectionPlan JSON file, or '-' to read from stdin",
    )

    p_load = sub.add_parser("load", help="Load a CorrectionPlan JSON from evidence_store by plan_id")
    p_load.add_argument("--evidence-store-root", required=True, help="Path to evidence_store/")
    p_load.add_argument("--plan-id", required=True, help="Plan ID (e.g., blake3:...)")
    p_load.add_argument(
        "--out",
        default="-",
        help="Output path for JSON, or '-' for stdout (default: '-')",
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
            if ns.plan_json == "-":
                plan_obj = json.loads(sys.stdin.read())
            else:
                plan_obj = json.loads(Path(ns.plan_json).read_text(encoding="utf-8"))

            out_path = persist_correction_plan_snapshot(
                evidence_store_root=evidence_store_root,
                correction_plan=plan_obj,
            )
            sys.stdout.write(str(out_path) + "\n")
            return 0

        if ns.cmd == "load":
            evidence_store_root = Path(ns.evidence_store_root)
            obj = load_correction_plan_snapshot(
                evidence_store_root=evidence_store_root,
                plan_id=str(ns.plan_id),
            )
            payload = json.dumps(obj, indent=2, sort_keys=True)

            if ns.out == "-":
                sys.stdout.write(payload + "\n")
            else:
                Path(ns.out).write_text(payload + "\n", encoding="utf-8")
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
