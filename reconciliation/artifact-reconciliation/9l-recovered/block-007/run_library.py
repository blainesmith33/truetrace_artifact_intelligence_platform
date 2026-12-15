"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """

    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError("run_library received non-Claim object")

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(f"Termination orchestration failed: {e}") from e


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="python -m aletheia_forensis run-library",
        description=(
            "run_library is a PROGRAMMATIC entry point.\n"
            "It requires already-evaluated termination Claims.\n\n"
            "If you are an operator trying to run the pipeline end-to-end, use the\n"
            "runner subcommands instead:\n"
            "  python -m aletheia_forensis dupe-mislabel ...\n"
            "  python -m aletheia_forensis plan ...\n"
            "  python -m aletheia_forensis dry-run ...\n"
            "  python -m aletheia_forensis apply ...\n"
            "  python -m aletheia_forensis operator-reports ...\n"
        ),
        formatter_class=argparse.RawTextHelpFormatter,
        add_help=True,
    )

    # We intentionally do NOT accept arguments to fabricate evaluated_claims.
    # That would violate evidence/termination governance. This CLI exists only to
    # prevent silent no-op confusion and to guide correct operator usage.
    p.add_argument(
        "--explain",
        action="store_true",
        help="Print why this module is not an operator CLI and exit.",
    )
    return p


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(list(argv) if argv is not None else None)

    # Always explain; there is no valid operator invocation path here.
    if ns.explain:
        parser.print_help(sys.stdout)
        return 0

    parser.print_help(sys.stderr)
    sys.stderr.write(
        "\nERROR: run_library is not directly runnable from the shell because it requires\n"
        "already-evaluated Claims. Use the runner subcommands listed above.\n"
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
