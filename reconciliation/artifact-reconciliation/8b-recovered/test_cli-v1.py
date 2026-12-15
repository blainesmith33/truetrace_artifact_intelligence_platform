import json
from pathlib import Path

from aletheia_forensis.advisory.cli import main
from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1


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


def test_cli_validate_and_render(tmp_path: Path, capsys):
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
