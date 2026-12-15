# src/aletheia_forensis/runners/correction_dry_run.py

from __future__ import annotations

import argparse
from pathlib import Path

from aletheia_forensis.runners.correction_plan_snapshot import (
    load_correction_plan_snapshot,
)
from aletheia_forensis.safety.from_correction_plan import (
    build_dry_run_report,
)
from aletheia_forensis.safety.validate import (
    validate_safety_artifact,
)
from aletheia_forensis.util.json_io import write_json_atomic


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.runners.correction_dry_run"
    )
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    evidence_store = repo_root / "evidence_store"

    plan = load_correction_plan_snapshot(
        evidence_store_root=evidence_store,
        plan_id=args.plan_id,
    )

    # SAFETY LAYER — DRY RUN ONLY
    report = build_dry_run_report(
        correction_plan=plan
    )

    validate_safety_artifact(report)

    out_path = (
        evidence_store
        / "reports"
        / "correction_dry_run"
        / f"{report['dry_run_report_id']}.json"
    )

    write_json_atomic(
        path=out_path,
        obj=report,
    )

    print(out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
