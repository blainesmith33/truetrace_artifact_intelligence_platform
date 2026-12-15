"""
Subsystem 8 — Advisory Intelligence Layer
Forensic CLI utilities (validation + rendering).

This module is intentionally conservative:
- it never generates advisory content
- it only validates and renders existing advisory artifacts
- it performs no live retrieval
- if retrieval_set_ids are present, the corresponding RetrievalSets MUST be provided
  explicitly and validated (no render-time network/disk lookup beyond explicit files)
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import sys
from typing import Any, Dict, Optional, List

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)
from aletheia_forensis.advisory.object import AdvisoryPacket
from aletheia_forensis.advisory.presentation import render_advisory_packet
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    AdvisoryValidationError,
    F7_InterfaceViolation,
)
from aletheia_forensis.advisory.retrieval_validate import (
    validate_retrieval_set_bytes,
)

_MAX_RETRIEVAL_SET_BYTES = 5 * 1024 * 1024  # 5 MiB hard cap (defense-in-depth)
_MAX_PACKET_BYTES = 5 * 1024 * 1024         # 5 MiB hard cap (defense-in-depth)


def _strict_load_json_bytes(data: bytes, *, label: str) -> Dict[str, Any]:
    """
    Strict JSON parsing for forensic CLI inputs.

    Properties:
    - Reject UTF-8 BOM
    - Strict UTF-8 decode
    - Reject trailing non-whitespace garbage (JSONDecoder.raw_decode + remainder)
    - Require top-level object
    """
    if data.startswith(b"\xef\xbb\xbf"):
        raise F7_InterfaceViolation(f"{label} must not include a UTF-8 BOM")

    try:
        text = data.decode("utf-8", errors="strict")
    except Exception as exc:
        raise F7_InterfaceViolation(f"{label} is not valid UTF-8") from exc

    decoder = json.JSONDecoder()
    try:
        obj, end = decoder.raw_decode(text)
    except Exception as exc:
        raise F7_InterfaceViolation(f"{label} is not valid JSON") from exc

    remainder = text[end:]
    if remainder.strip():
        raise F7_InterfaceViolation(f"{label} contains trailing non-whitespace content")

    if not isinstance(obj, dict):
        raise F7_InterfaceViolation(f"{label} must be a top-level JSON object")

    return obj


def _read_regular_file_bytes(path: str, *, label: str, max_bytes: int) -> bytes:
    """
    Hardened file read:
    - path must exist
    - must be a regular file (not dir, not fifo, not device, etc.)
    - reject symlinks (defense-in-depth: avoids surprising traversal)
    - enforce max_bytes
    """
    if "\x00" in path:
        raise F7_InterfaceViolation(f"{label} path contains NUL byte")

    try:
        st = os.lstat(path)
    except FileNotFoundError as exc:
        raise F7_InterfaceViolation(f"{label} does not exist: {path}") from exc
    except Exception as exc:
        raise F7_InterfaceViolation(f"Failed to stat {label}: {path}") from exc

    if stat.S_ISLNK(st.st_mode):
        raise F7_InterfaceViolation(f"{label} must not be a symlink: {path}")

    if not stat.S_ISREG(st.st_mode):
        # This covers directories and special files.
        raise F7_InterfaceViolation(f"{label} must be a regular file: {path}")

    if st.st_size <= 0:
        raise F7_InterfaceViolation(f"{label} file is empty: {path}")

    if st.st_size > max_bytes:
        raise F7_InterfaceViolation(f"{label} file exceeds max_bytes={max_bytes}: {path}")

    try:
        with open(path, "rb") as f:
            data = f.read()
    except Exception as exc:
        raise F7_InterfaceViolation(f"Failed to read {label}: {path}") from exc

    # Double-check actual read size (in case of races)
    if len(data) > max_bytes:
        raise F7_InterfaceViolation(f"{label} file exceeds max_bytes={max_bytes}: {path}")

    return data


def _load_packet(path: str) -> Dict[str, Any]:
    pkt_bytes = _read_regular_file_bytes(path, label="AdvisoryPacket", max_bytes=_MAX_PACKET_BYTES)
    return _strict_load_json_bytes(pkt_bytes, label="AdvisoryPacket")


def _parse_retrieval_map(values: Optional[List[str]]) -> Dict[str, str]:
    """
    Parse --retrieval-map entries of the form: <retrieval_set_id>=<path>
    """
    mapping: Dict[str, str] = {}
    if not values:
        return mapping

    for v in values:
        if "=" not in v:
            raise F7_InterfaceViolation("Invalid --retrieval-map entry (expected id=path)")
        rid, path = v.split("=", 1)
        rid = rid.strip()
        path = path.strip()

        if not rid or not path:
            raise F7_InterfaceViolation("Invalid --retrieval-map entry (empty id or path)")

        # basic safety: disallow NULs (can confuse downstream tooling)
        if "\x00" in rid or "\x00" in path:
            raise F7_InterfaceViolation("Invalid --retrieval-map entry (NUL byte)")

        if rid in mapping:
            raise F7_InterfaceViolation(f"Duplicate retrieval_set_id mapping: {rid}")

        mapping[rid] = path
    return mapping


def _validate_retrieval_sets(packet_dict: Dict[str, Any], retrieval_map: Dict[str, str]) -> None:
    """
    Enforce: no live retrieval.
    If packet references retrieval_set_ids, caller MUST provide matching RetrievalSets.

    HARDENING:
    - RetrievalSets are loaded as BYTES from regular files only (no symlinks, no dirs)
    - validate_retrieval_set_bytes() enforces strict JSON + schema + invariants
    - expected_retrieval_set_id binding is enforced against the mapping key (<id>=<path>)
    """
    rs_ids = list(packet_dict.get("retrieval_set_ids", []))
    if not rs_ids:
        return

    missing = [rid for rid in rs_ids if rid not in retrieval_map]
    if missing:
        raise F7_InterfaceViolation(
            "RetrievalSet(s) required but not provided via --retrieval-map: "
            + ", ".join(missing)
        )

    rs_schema = load_retrieval_set_schema_v1()

    for rid in rs_ids:
        rs_path = retrieval_map[rid]
        rs_bytes = _read_regular_file_bytes(
            rs_path,
            label=f"RetrievalSet({rid})",
            max_bytes=_MAX_RETRIEVAL_SET_BYTES,
        )

        rs = validate_retrieval_set_bytes(
            rs_bytes,
            schema=rs_schema,
            expected_retrieval_set_id=rid,
            max_bytes=_MAX_RETRIEVAL_SET_BYTES,
        )

        # Require the file's own retrieval_set_id field matches the mapping id
        if rs.get("retrieval_set_id") != rid:
            raise F7_InterfaceViolation(
                f"RetrievalSet JSON retrieval_set_id field mismatch for {rid}"
            )


def _cmd_validate(args: argparse.Namespace) -> int:
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
        packet_dict = _load_packet(args.packet)

        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
        _validate_retrieval_sets(packet_dict, retrieval_map)
    except AdvisoryValidationError as e:
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2
    except Exception as e:
        # Safety net: should be rare; still machine readable.
        sys.stderr.write(f"INVALID UNKNOWN_ERROR {str(e)}\n")
        return 2

    sys.stdout.write("VALID\n")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
        packet_dict = _load_packet(args.packet)

        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
        _validate_retrieval_sets(packet_dict, retrieval_map)
    except AdvisoryValidationError as e:
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2
    except Exception as e:
        sys.stderr.write(f"INVALID UNKNOWN_ERROR {str(e)}\n")
        return 2

    packet = AdvisoryPacket(packet_dict)
    rendered = render_advisory_packet(packet)
    sys.stdout.write(rendered)
    if not rendered.endswith("\n"):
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
    common.add_argument(
        "--retrieval-map",
        action="append",
        default=None,
        help="Map retrieval_set_id to RetrievalSet JSON path: <id>=<path>. Repeatable.",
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
