from __future__ import annotations

import argparse
import runpy
import sys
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
            "This is a thin entrypoint that delegates to existing runner modules."
        ),
        formatter_class=argparse.RawTextHelpFormatter,
    )

    sub = p.add_subparsers(dest="command")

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


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.command:
        parser.print_help(sys.stdout)
        return 2

    module_name = MODULE_BY_COMMAND.get(ns.command)
    if not module_name:
        parser.print_help(sys.stdout)
        return 2

    forwarded = list(ns.args or [])
    if forwarded[:1] == ["--"]:
        forwarded = forwarded[1:]

    return _run_module_as_main(module_name, forwarded)
