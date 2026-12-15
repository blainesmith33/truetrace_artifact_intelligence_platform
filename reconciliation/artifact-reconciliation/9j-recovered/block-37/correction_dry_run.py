from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Mapping, Optional

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------------------
# Compatibility API (required by tests)
# --------------------------------------------------------------------------------------

def build_safety_dry_run_report_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    file_location_index: Optional[Mapping[str, Any]] = None,
    media_root: Optional[Path] = None,
    evidence_snapshot_id: Optional[str] = None,
    policy_snapshot_id: Optional[str] = None,
    toolchain_manifest_id: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Back-compat shim expected by tests.

    The dry-run report is derived *primarily* from the CorrectionPlan itself.
    Extra parameters (file_location_index/media_root/explicit ids) are accepted
    for API stability; if provided, we sanity-check they match the plan when possible.
    """
    # Basic sanity checks against the plan, but do not invent/override authoritative ids.
    if evidence_snapshot_id is not None:
        xs = correction_plan.get("evidence_snapshot_ids")
        if isinstance(xs, list) and xs:
            if str(xs[0]) != str(evidence_snapshot_id):
                raise ValueError("evidence_snapshot_id does not match correction_plan.evidence_snapshot_ids[0]")

    if policy_snapshot_id is not None:
        if str(correction_plan.get("policy_snapshot_id")) != str(policy_snapshot_id):
            raise ValueError("policy_snapshot_id does not match correction_plan.policy_snapshot_id")

    if toolchain_manifest_id is not None:
        if str(correction_plan.get("toolchain_manifest_id")) != str(toolchain_manifest_id):
            raise ValueError("toolchain_manifest_id does not match correction_plan.toolchain_manifest_id")

    # NOTE: file_location_index/media_root are intentionally not consumed by the schema-level report.
    _ = file_location_index
    _ = media_root

    return build_dry_run_report(correction_plan=correction_plan)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

    # SafetyDryRunReportSchema:1 uses artifact_id (not report_id).
    artifact_id = str(report.get("artifact_id") or "")
    if not artifact_id:
        raise SystemExit("ERROR: dry run report missing required field: artifact_id")

    out_dir = repo_root / "evidence_store" / "reports" / "correction_dry_run" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / f"{artifact_id.replace(':', '_')}.json"
    write_json_atomic(out_path, report)

    print(str(out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
