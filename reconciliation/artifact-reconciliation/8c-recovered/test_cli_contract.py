"""
Subsystem 8 — Advisory Intelligence Layer

CLI OUTPUT CONTRACT LOCK (CI ENFORCED)

The CLI is a forensic tool. Its output must be:
- stable
- single-line parseable (for VALID/INVALID)
- free of tracebacks and extra noise

Contract:
- Success: rc=0, stdout == "VALID\\n", stderr == ""
- Failure: rc=2, stdout == "", stderr matches:
    "INVALID <FAILURE_CODE> <message>\\n"
  where <FAILURE_CODE> is uppercase snake case (or UNKNOWN_ERROR).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from aletheia_forensis.advisory.cli import main
from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1


_INVALID_LINE_RE = re.compile(r"^INVALID ([A-Z0-9_]+) (.+)\n\Z")


def _env():
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": "p1",
        "evidence_snapshot_id": "e1",
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": "NONE",
    }


def _section():
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text="ok")],
    )


def _write_valid_packet(path: Path) -> None:
    schema = load_advisory_packet_schema_v1()
    pkt = build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )
    path.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")


def test_cli_validate_success_output_is_exact(tmp_path: Path, capsys):
    p = tmp_path / "packet.json"
    _write_valid_packet(p)

    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
        ]
    )
    assert rc == 0

    out = capsys.readouterr()
    assert out.out == "VALID\n"
    assert out.err == ""


def test_cli_render_success_writes_no_stderr(tmp_path: Path, capsys):
    p = tmp_path / "packet.json"
    _write_valid_packet(p)

    rc = main(
        [
            "render",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
        ]
    )
    assert rc == 0

    out = capsys.readouterr()
    assert out.err == ""
    # render content is free-form, but must exist
    assert len(out.out) > 0


def test_cli_failure_emits_single_line_invalid_format(tmp_path: Path, capsys):
    # Nonexistent packet path should fail cleanly, no traceback.
    missing = tmp_path / "does_not_exist.json"

    rc = main(
        [
            "validate",
            "--packet",
            str(missing),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
        ]
    )
    assert rc == 2

    out = capsys.readouterr()
    assert out.out == ""

    # Must be exactly one line, with our stable prefix.
    assert _INVALID_LINE_RE.match(out.err), out.err

    # No tracebacks in forensic CLI output
    assert "Traceback" not in out.err


def test_cli_failure_format_for_snapshot_binding_mismatch(tmp_path: Path, capsys):
    p = tmp_path / "packet.json"
    _write_valid_packet(p)

    # Use wrong expected ids to trigger advisory validation failure
    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "WRONG_E",
            "--policy-snapshot-id",
            "WRONG_P",
        ]
    )
    assert rc == 2

    out = capsys.readouterr()
    assert out.out == ""
    m = _INVALID_LINE_RE.match(out.err)
    assert m, out.err

    code = m.group(1)
    # Should be a declared failure code (not necessarily UNKNOWN_ERROR)
    assert code in {
        "F2_SNAPSHOT_BINDING_ERROR",
        "F1_SCHEMA_VIOLATION",
        "F3_DETERMINISM_ENVELOPE_ERROR",
        "F4_AUTHORITY_LEAKAGE",
        "F5_CONFLICT_DETECTED",
        "F7_INTERFACE_VIOLATION",
        "F10_INTERNAL_INVARIANT_BROKEN",
        "UNKNOWN_ERROR",
    }
