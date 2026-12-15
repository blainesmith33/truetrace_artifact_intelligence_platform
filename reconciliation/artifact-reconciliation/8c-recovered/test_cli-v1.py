import json
from pathlib import Path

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
    """
    Construct a RetrievalSet that matches the hardened invariants:
    - excerpt_hash must be valid blake3 hex of excerpt_text
    - retrieval_set_id must match deterministic compute_retrieval_set_id(material)
    """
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


def test_cli_retrieval_set_rejects_utf8_bom(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    # Write BOM-prefixed JSON bytes (must be rejected)
    rs_bytes = b"\xef\xbb\xbf" + json.dumps(rs, sort_keys=True).encode("utf-8")
    rs_path = tmp_path / "rs_bom.json"
    rs_path.write_bytes(rs_bytes)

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
            f"{rid}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "BOM" in err


def test_cli_retrieval_set_rejects_trailing_garbage(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    rs_bytes = json.dumps(rs, sort_keys=True).encode("utf-8") + b"\nGARBAGE"
    rs_path = tmp_path / "rs_garbage.json"
    rs_path.write_bytes(rs_bytes)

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
            f"{rid}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "trailing" in err.lower()


def test_cli_retrieval_set_rejects_invalid_utf8(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    # Invalid UTF-8 bytes: must hard-fail before any advisory processing
    rs_path = tmp_path / "rs_bad_utf8.json"
    rs_path.write_bytes(b"\xff\xfe\xfa\xfb")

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
            f"{rid}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "utf-8" in err.lower()


def test_cli_retrieval_set_rejects_oversized_file(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    # CLI hard cap is 5 MiB; exceed by 1 byte
    rs_path = tmp_path / "rs_oversize.json"
    rs_path.write_bytes(b"a" * (5 * 1024 * 1024 + 1))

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
            f"{rid}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "exceeds" in err.lower() or "max_bytes" in err.lower()


def test_cli_retrieval_set_rejects_wrong_id_binding(tmp_path: Path, capsys):
    rs = _retrieval_set()
    real_id = rs["retrieval_set_id"]

    rs_path = tmp_path / "rs.json"
    rs_path.write_bytes(json.dumps(rs, sort_keys=True).encode("utf-8"))

    # Flip last hex digit to keep a valid-looking 64-hex id
    bad_id_last = "0" if real_id[-1] != "0" else "1"
    bad_id = real_id[:-1] + bad_id_last

    pkt = _build_packet(retrieval_ids=[bad_id])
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
            f"{bad_id}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "mismatch" in err.lower()


def test_cli_retrieval_set_rejects_internal_field_mismatch(tmp_path: Path, capsys):
    rs = _retrieval_set()
    rid = rs["retrieval_set_id"]

    # Keep material identical so computed id matches mapping id,
    # but make the JSON field disagree so CLI's post-parse check fires.
    rs["retrieval_set_id"] = "NOT_THE_ID"

    rs_path = tmp_path / "rs_field_mismatch.json"
    rs_path.write_bytes(json.dumps(rs, sort_keys=True).encode("utf-8"))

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
            f"{rid}={rs_path}",
        ]
    )
    assert rc == 2
    err = capsys.readouterr().err
    assert "INVALID" in err
    assert "retrieval_set_id field mismatch" in err.lower()
