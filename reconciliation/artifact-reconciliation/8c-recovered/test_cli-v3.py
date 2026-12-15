import json
import os
import re
from pathlib import Path

import pytest
from blake3 import blake3

from aletheia_forensis.advisory.cli import main
from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id


_INVALID_LINE_RE = re.compile(r"^INVALID [A-Z0-9_]+ .+\n$")


def _env(*, advisory_retrieval_set_id: str = "NONE"):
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
        "advisory_retrieval_set_id": advisory_retrieval_set_id,
    }


def _section():
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text="ok")],
    )


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _retrieval_set(*, excerpt_text: str = "example text"):
    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))

    rs = {
        "retrieval_set_id": "PENDING",
        "schema_version": 1,
        "retrieval_timestamp": "2026-01-01T00:00:00Z",
        "sources": [
            {"source_id": "s1", "kind": "local_corpus", "locator": "test"}
        ],
        "items": [
            {
                "item_id": "i1",
                "source_id": "s1",
                "excerpt_hash": excerpt_hash,
                "excerpt_text": excerpt_text,
                "relevance_rationale": "relevant",
            }
        ],
    }
    rid = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = rid
    return rs


def _build_packet(*, retrieval_ids):
    schema = load_advisory_packet_schema_v1()
    binding = "NONE"
    if retrieval_ids:
        binding = compute_advisory_retrieval_binding_id(list(retrieval_ids))

    return build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=list(retrieval_ids),
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )


def test_cli_validate_and_render(tmp_path: Path, capsys):
    schema = load_advisory_packet_schema_v1()

    pkt = build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id="NONE"),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )

    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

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
    out = capsys.readouterr().out.strip()
    assert out == "VALID"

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
    rendered = capsys.readouterr().out
    assert "NON-AUTHORITATIVE" in rendered
    assert "Advisory Packet ID:" in rendered


def test_cli_requires_retrieval_set_mapping_when_referenced(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rs_path = tmp_path / "rs.json"
    rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")

    pkt = _build_packet(retrieval_ids=[rs["retrieval_set_id"]])

    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

    # Missing --retrieval-map should fail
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
    assert rc == 2
    err = capsys.readouterr().err
    assert "RetrievalSet(s) required" in err

    # With mapping it should pass
    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
            "--retrieval-map",
            f"{rs['retrieval_set_id']}={rs_path}",
        ]
    )
    assert rc == 0
    out = capsys.readouterr().out.strip()
    assert out == "VALID"


def test_cli_packet_rejects_utf8_bom(tmp_path: Path, capsys):
    pkt = _build_packet(retrieval_ids=[])
    p = tmp_path / "packet_bom.json"
    p.write_bytes(b"\xef\xbb\xbf" + json.dumps(pkt, sort_keys=True).encode("utf-8"))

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
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "invalid" in err
    assert "bom" in err


def test_cli_packet_rejects_trailing_garbage(tmp_path: Path, capsys):
    pkt = _build_packet(retrieval_ids=[])
    p = tmp_path / "packet_garbage.json"
    p.write_bytes(json.dumps(pkt, sort_keys=True).encode("utf-8") + b"\nGARBAGE")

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
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "invalid" in err
    assert "trailing" in err


def test_cli_packet_rejects_invalid_utf8(tmp_path: Path, capsys):
    p = tmp_path / "packet_bad_utf8.json"
    p.write_bytes(b"\xff\xfe\xfa\xfb")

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
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "invalid" in err
    assert "utf-8" in err


def test_cli_packet_rejects_oversized_file(tmp_path: Path, capsys):
    p = tmp_path / "packet_oversize.json"
    # CLI hard cap is 5 MiB; exceed by 1 byte
    p.write_bytes(b"a" * (5 * 1024 * 1024 + 1))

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
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "invalid" in err
    assert "max_bytes" in err or "exceeds" in err


def test_cli_retrieval_map_rejects_directory(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    # directory instead of file
    rs_dir = tmp_path / "rs_dir"
    rs_dir.mkdir()

    pkt = _build_packet(retrieval_ids=[rid])
    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
            "--retrieval-map",
            f"{rid}={rs_dir}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "regular file" in err or "must be a regular file" in err


def test_cli_retrieval_map_rejects_missing_file(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    missing = tmp_path / "missing.json"

    pkt = _build_packet(retrieval_ids=[rid])
    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
            "--retrieval-map",
            f"{rid}={missing}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "does not exist" in err


def test_cli_retrieval_map_rejects_symlink(tmp_path: Path, capsys):
    if not hasattr(os, "symlink"):
        pytest.skip("symlink not supported on this platform")

    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    real = tmp_path / "real_rs.json"
    real.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")

    link = tmp_path / "link_rs.json"
    try:
        os.symlink(str(real), str(link))
    except OSError:
        pytest.skip("symlink creation not permitted in this environment")

    pkt = _build_packet(retrieval_ids=[rid])
    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

    rc = main(
        [
            "validate",
            "--packet",
            str(p),
            "--evidence-snapshot-id",
            "e1",
            "--policy-snapshot-id",
            "p1",
            "--retrieval-map",
            f"{rid}={link}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err.lower()
    assert "symlink" in err


# ─────────────────────────────────────────────────────────────────────────────
# Output format invariants (lockdown)
# ─────────────────────────────────────────────────────────────────────────────

def test_cli_validate_success_output_is_exact(tmp_path: Path, capsys):
    pkt = _build_packet(retrieval_ids=[])
    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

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
    captured = capsys.readouterr()
    assert captured.err == ""
    assert captured.out == "VALID\n"


def test_cli_render_success_writes_no_stderr(tmp_path: Path, capsys):
    pkt = _build_packet(retrieval_ids=[])
    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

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
    captured = capsys.readouterr()
    assert captured.err == ""
    assert "NON-AUTHORITATIVE" in captured.out


@pytest.mark.parametrize(
    "argv_builder",
    [
        # Invalid UTF-8 packet triggers CLI interface rejection
        lambda tmp_path: (
            [
                "validate",
                "--packet",
                str((tmp_path / "bad_utf8.json").write_bytes(b"\xff\xfe\xfa\xfb") or (tmp_path / "bad_utf8.json")),
                "--evidence-snapshot-id",
                "e1",
                "--policy-snapshot-id",
                "p1",
            ]
        ),
    ],
)
def test_cli_failure_emits_single_line_invalid_format(tmp_path: Path, capsys, argv_builder):
    argv = argv_builder(tmp_path)
    rc = main(argv)
    assert rc == 2

    captured = capsys.readouterr()
    assert captured.out == ""
    assert _INVALID_LINE_RE.match(captured.err), f"stderr did not match invariant: {captured.err!r}"
    assert "\n" in captured.err and captured.err.count("\n") == 1


def test_cli_failure_format_for_missing_retrieval_map(tmp_path: Path, capsys):
    rs = _retrieval_set()
    pkt = _build_packet(retrieval_ids=[rs["retrieval_set_id"]])

    p = tmp_path / "packet.json"
    p.write_text(json.dumps(pkt, sort_keys=True), encoding="utf-8")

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
    assert rc == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert _INVALID_LINE_RE.match(captured.err), f"stderr did not match invariant: {captured.err!r}"
    assert "\n" in captured.err and captured.err.count("\n") == 1
    assert "RetrievalSet(s) required" in captured.err
