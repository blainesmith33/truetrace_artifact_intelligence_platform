"""
Subsystem 8 — Advisory Intelligence Layer
Forensic CLI utilities (validation + rendering).

This module is intentionally conservative:
- it never generates advisory content
- it only validates and renders existing advisory artifacts
- it performs no live retrieval
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, Optional

from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.object import AdvisoryPacket
from aletheia_forensis.advisory.presentation import render_advisory_packet
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    AdvisoryValidationError,
)


def _load_json_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object")
    return data


def _cmd_validate(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)

    schema = load_advisory_packet_schema_v1()
    try:
        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
    except AdvisoryValidationError as e:
        # Strict, machine-readable error line
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2
    except Exception as e:
        sys.stderr.write(f"INVALID UNKNOWN_ERROR {str(e)}\n")
        return 2

    sys.stdout.write("VALID\n")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)

    schema = load_advisory_packet_schema_v1()
    try:
        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
    except AdvisoryValidationError as e:
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2

    packet = AdvisoryPacket(packet_dict)
    sys.stdout.write(render_advisory_packet(packet))
    if not render_advisory_packet(packet).endswith("\n"):
        sys.stdout.write("\n")
    return 0


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="af-advisory",
        description="Aletheia Forensis — Subsystem 8 Advisory CLI (non-authoritative).",
    )

    sub = p.add_subparsers(dest="cmd", required=True)

    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--packet", required=True, help="Path to AdvisoryPacket JSON")
    common.add_argument(
        "--evidence-snapshot-id",
        required=True,
        dest="evidence_snapshot_id",
        help="Expected evidence_snapshot_id binding",
    )
    common.add_argument(
        "--policy-snapshot-id",
        required=True,
        dest="policy_snapshot_id",
        help="Expected policy_snapshot_id binding",
    )

    v = sub.add_parser("validate", parents=[common], help="Validate AdvisoryPacket JSON")
    v.set_defaults(fn=_cmd_validate)

    r = sub.add_parser("render", parents=[common], help="Validate then render AdvisoryPacket")
    r.set_defaults(fn=_cmd_render)

    return p


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main())
