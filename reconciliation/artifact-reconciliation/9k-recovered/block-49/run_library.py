"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL

NOTE (CLI behavior):
This file primarily defines the *library* entry point `run_library(...)`.
If invoked as a module (python -m aletheia_forensis.run_library), we provide
a *minimal* CLI shim that FAILS FAST with an explicit message unless/ until
a full "claim evaluation pipeline" is wired in.

This prevents silent exit-0 no-op runs that appear to "do nothing" and avoids
terminal spam/crashes from accidental misuse.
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


def _build_arg_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="python -m aletheia_forensis.run_library",
        add_help=True,
        description=(
            "Aletheia Forensis runtime entry point.\n\n"
            "This module is a LIBRARY entry point. It requires evaluated Claim objects.\n"
            "A full CLI pipeline (media_root -> EvidenceSnapshot -> evaluated claims -> Termination)\n"
            "is not wired in this repo state.\n\n"
            "This shim exists to prevent silent no-op exit-0 runs."
        ),
    )
    ap.add_argument(
        "--media-root",
        type=str,
        default=None,
        help="(reserved) Media root for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--policy-snapshot-id",
        type=str,
        default=None,
        help="(reserved) Policy snapshot id for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--toolchain-manifest-id",
        type=str,
        default=None,
        help="(reserved) Toolchain manifest id for a future integrated pipeline. Not implemented.",
    )
    ap.add_argument(
        "--repo-root",
        type=str,
        default=None,
        help="(reserved) Repo root for a future integrated pipeline. Not implemented.",
    )
    return ap


def main(argv: list[str] | None = None) -> int:
    # Parse args only to provide a clean UX; we do not execute a pipeline here.
    _ = _build_arg_parser().parse_args(argv)

    msg = (
        "ERROR: aletheia_forensis.run_library is not a runnable CLI pipeline in this repo state.\n"
        "\n"
        "What you can run right now (these DO have CLIs):\n"
        "  - python -m aletheia_forensis.dev_diagnosis_test <media_root>\n"
        "  - python -m aletheia_forensis.runners.quality_snapshot ...\n"
        "  - python -m aletheia_forensis.runners.dupe_mislabel_snapshot ...\n"
        "  - python -m aletheia_forensis.runners.correction_dry_run ...\n"
        "\n"
        "To make run_library executable, we need to add a package-level CLI (__main__.py)\n"
        "or a dedicated runner that performs: snapshot load -> claim evaluation -> run_library(...).\n"
    )
    sys.stderr.write(msg)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
