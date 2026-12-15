from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Mapping

from aletheia_forensis.safety.from_correction_plan import build_dry_run_report
from aletheia_forensis.util.atomic_write import write_json_atomic


def build_safety_dry_run_report_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    file_location_index: Mapping[str, Any],
    media_root: Path,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
    """
    Test-facing convenience wrapper.

    Current safety dry-run report derivation is driven by the correction_plan.
    The extra parameters are accepted to match the runner-level contract used
    by apply/approval workflows and future path-resolution checks.
    """
    # Minimal hard checks for sanity (do not invent schema fields here).
    if not isinstance(file_location_index, Mapping):
        raise TypeError("file_location_index must be a mapping")
    if not isinstance(media_root, Path):
        media_root = Path(media_root)

    # Ensure provided bindings are not empty (caller may supply redundant bindings).
    for k, v in (
        ("evidence_snapshot_id", evidence_snapshot_id),
        ("policy_snapshot_id", policy_snapshot_id),
        ("toolchain_manifest_id", toolchain_manifest_id),
    ):
        if not isinstance(v, str) or not v:
            raise ValueError(f"{k} missing/invalid")

    # For now: report is computed from the plan (which already carries bindings).
    return build_dry_run_report(correction_plan=correction_plan)


def _load_plan(*, repo_root: Path, plan_id: str) -> Dict[str, Any]:
    plans_root = repo_root / "evidence_store" / "plans" / "correction_plans" / "blake3"
    fn = plan_id.replace(":", "_") + ".json"
    p = plans_root / fn
    if not p.exists():
        raise SystemExit(f"ERROR: plan snapshot not found: {p}")
    return json.loads(p.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--plan-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    plan = _load_plan(repo_root=repo_root, plan_id=str(args.plan_id))

    report = build_dry_run_report(correction_plan=plan)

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
