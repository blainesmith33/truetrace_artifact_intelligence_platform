from __future__ import annotations

import argparse
import io
import json
import runpy
import sys
from contextlib import redirect_stdout
from pathlib import Path
from typing import List, Optional


# Map user-facing subcommands -> existing module entrypoints.
# We intentionally execute these modules "as __main__" so that any existing
# CLI blocks inside them run without us changing locked subsystem code.
MODULE_BY_COMMAND = {
    "run-library": "aletheia_forensis.run_library",
    "dupe-mislabel": "aletheia_forensis.runners.dupe_mislabel_snapshot",
    "quality": "aletheia_forensis.runners.quality_snapshot",
    "plan": "aletheia_forensis.runners.correction_plan_snapshot",
    "dry-run": "aletheia_forensis.runners.correction_dry_run",
    "apply": "aletheia_forensis.runners.correction_apply",
    "operator-reports": "aletheia_forensis.runners.operator_reports",
    "doctor-report": "aletheia_forensis.runners.doctor_report_cli",
}


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis",
        description=(
            "Aletheia Forensis operator CLI wrapper.\n"
            "This is a thin entrypoint that delegates to existing runner modules.\n"
            "It also provides a composite 'pipeline' command for end-to-end ergonomics."
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )

    sub = p.add_subparsers(dest="command")

    # Composite pipeline command (real orchestrator; not a delegated module).
    sp_pipe = sub.add_parser(
        "pipeline",
        help="Run dupe/mislabel -> persist plan -> safety dry-run (end-to-end operator path)",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    sp_pipe.add_argument("--repo-root", required=True, help="Repository root (contains evidence_store/)")
    sp_pipe.add_argument("--policy-snapshot-id", required=True)
    sp_pipe.add_argument("--evidence-snapshot-id", required=True)
    sp_pipe.add_argument("--toolchain-manifest-id", required=True)

    # Delegated module commands (pass-through).
    for cmd, mod in sorted(MODULE_BY_COMMAND.items(), key=lambda kv: kv[0]):
        sp = sub.add_parser(
            cmd,
            help=f"Run {mod} as a CLI module",
            formatter_class=argparse.RawTextHelpFormatter,
        )
        sp.add_argument(
            "args",
            nargs=argparse.REMAINDER,
            help=(
                "Arguments forwarded to the underlying module.\n"
                "Tip: use '--' before forwarded args to avoid argparse ambiguity.\n"
                "Example:\n"
                "  python -m aletheia_forensis run-library -- --help"
            ),
        )

    return p


def _run_module_as_main(module_name: str, argv_tail: List[str]) -> int:
    # Make forwarded argv visible to the delegated module exactly as if it were run directly.
    sys.argv = [module_name] + argv_tail

    try:
        runpy.run_module(module_name, run_name="__main__")
        return 0
    except SystemExit as e:
        # Respect explicit exit codes from the delegated module.
        code = e.code
        if code is None:
            return 0
        if isinstance(code, int):
            return code
        return 1


def _run_pipeline(*, repo_root: Path, policy_snapshot_id: str, evidence_snapshot_id: str, toolchain_manifest_id: str) -> int:
    # Import here to keep CLI import surface minimal unless pipeline is used.
    from aletheia_forensis.runners import dupe_mislabel_snapshot as dm
    from aletheia_forensis.runners import correction_dry_run as dr
    from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

    # 1) Run dupe/mislabel and capture the plan JSON it prints.
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = dm.main(
            [
                "--repo-root",
                str(repo_root),
                "--policy-snapshot-id",
                policy_snapshot_id,
                "--evidence-snapshot-id",
                evidence_snapshot_id,
                "--toolchain-manifest-id",
                toolchain_manifest_id,
            ]
        )
    if rc != 0:
        sys.stderr.write(f"ERROR: dupe-mislabel runner failed with exit={rc}\n")
        return rc

    plan_text = buf.getvalue().strip()
    if not plan_text:
        sys.stderr.write("ERROR: dupe-mislabel produced no output (expected CorrectionPlan JSON)\n")
        return 1

    try:
        plan_obj = json.loads(plan_text)
    except json.JSONDecodeError as e:
        sys.stderr.write(f"ERROR: dupe-mislabel output was not valid JSON: {e}\n")
        return 1

    plan_id = plan_obj.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        sys.stderr.write("ERROR: CorrectionPlan missing required field: plan_id\n")
        return 1

    # 2) Persist plan snapshot deterministically.
    evidence_store_root = repo_root / "evidence_store"
    try:
        plan_path = persist_correction_plan_snapshot(
            evidence_store_root=evidence_store_root,
            correction_plan=plan_obj,
        )
    except Exception as e:
        sys.stderr.write(f"ERROR: failed to persist CorrectionPlan snapshot: {e}\n")
        return 1

    # 3) Run safety dry-run; it prints the report path.
    buf2 = io.StringIO()
    with redirect_stdout(buf2):
        rc2 = dr.main(["--repo-root", str(repo_root), "--plan-id", str(plan_id)])
    if rc2 != 0:
        sys.stderr.write(f"ERROR: dry-run runner failed with exit={rc2}\n")
        return rc2

    dry_run_report_path = buf2.getvalue().strip()
    if not dry_run_report_path:
        sys.stderr.write("ERROR: dry-run produced no output (expected report path)\n")
        return 1

    # 4) Emit machine-readable summary (single JSON object).
    summary = {
        "plan_id": plan_id,
        "plan_path": str(plan_path),
        "dry_run_report_path": dry_run_report_path,
    }
    sys.stdout.write(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.command:
        parser.print_help(sys.stdout)
        return 2

    if ns.command == "pipeline":
        return _run_pipeline(
            repo_root=Path(ns.repo_root),
            policy_snapshot_id=str(ns.policy_snapshot_id),
            evidence_snapshot_id=str(ns.evidence_snapshot_id),
            toolchain_manifest_id=str(ns.toolchain_manifest_id),
        )

    module_name = MODULE_BY_COMMAND.get(ns.command)
    if not module_name:
        parser.print_help(sys.stdout)
        return 2

    forwarded = list(ns.args or [])
    if forwarded[:1] == ["--"]:
        forwarded = forwarded[1:]

    return _run_module_as_main(module_name, forwarded)
