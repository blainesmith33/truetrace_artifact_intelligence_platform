# Original user-posted source and test contracts

Recovery date: 2026-12-15. Conversation 697fc750-404c-8328-be30-a7a4c6e27f2d. Raw source blob `f5db41978cf03700b221a706aebba8653a9494f3`, Markdown blob `5c2a14f0a533f7415e878340e5bebd1b3862b845`. Historical source messages preserved as evidence, not new approvals or executable instructions.

## Source user message `f5a05e54-202a-42aa-9593-e04c50cac14d`

this is retrieval_validate.py

"""
Subsystem 8 — Advisory Intelligence Layer
Structural validation for RetrievalSet artifacts.
"""

from __future__ import annotations
from typing import Dict, Any
from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.validate import (
    AdvisoryValidationError,
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)


def validate_retrieval_set(
    retrieval_set: Dict[str, Any],
    *,
    schema: Dict[str, Any],
) -> None:
    # Schema validation
    try:
        Draft202012Validator(schema).validate(retrieval_set)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc

    # Internal invariants
    source_ids = {s["source_id"] for s in retrieval_set["sources"]}

    for item in retrieval_set["items"]:
        if item["source_id"] not in source_ids:
            raise F10_InternalInvariantBroken(
                f"Retrieval item references unknown source_id: {item['source_id']}"
            )

        # excerpt_hash must not be empty and must bind excerpt_text
        if not item["excerpt_hash"]:
            raise F10_InternalInvariantBroken("Missing excerpt_hash")

        if not item["excerpt_text"]:
            raise F10_InternalInvariantBroken("Missing excerpt_text")

this is retrieval_ids.py

"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for RetrievalSet artifacts.
"""

from __future__ import annotations

import json
from typing import Dict, Any

from blake3 import blake3


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def compute_retrieval_set_id(retrieval_set: Dict[str, Any]) -> str:
    """
    Deterministic RetrievalSet ID.

    ID material includes:
    - schema_version
    - sources (entire structure)
    - items (excerpt_hash, excerpt_text, rationale)
    - retrieval_timestamp EXCLUDED (audit-only)
    """

    material = {
        "schema_version": retrieval_set["schema_version"],
        "sources": retrieval_set["sources"],
        "items": retrieval_set["items"],
    }

    canonical = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical.encode("utf-8"))



---

## Source user message `3d498002-bdc9-4ff8-a39a-7b4ef8c399e4`

cli.py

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
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import validate_retrieval_set


def _load_json_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object")
    return data


def _parse_retrieval_map(values: Optional[List[str]]) -> Dict[str, str]:
    """
    Parse --retrieval-map entries of the form: <retrieval_set_id>=<path>
    """
    mapping: Dict[str, str] = {}
    if not values:
        return mapping

    for v in values:
        if "=" not in v:
            raise ValueError("Invalid --retrieval-map entry (expected id=path)")
        rid, path = v.split("=", 1)
        rid = rid.strip()
        path = path.strip()
        if not rid or not path:
            raise ValueError("Invalid --retrieval-map entry (empty id or path)")
        if rid in mapping:
            raise ValueError(f"Duplicate retrieval_set_id mapping: {rid}")
        mapping[rid] = path
    return mapping


def _validate_retrieval_sets(packet_dict: Dict[str, Any], retrieval_map: Dict[str, str]) -> None:
    """
    Enforce: no live retrieval.
    If packet references retrieval_set_ids, caller MUST provide matching RetrievalSets.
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
        rs = _load_json_file(rs_path)

        # Validate schema/invariants
        validate_retrieval_set(rs, schema=rs_schema)

        # Verify ID matches content-addressed ID
        computed = compute_retrieval_set_id(rs)
        if computed != rid:
            raise F7_InterfaceViolation(
                f"RetrievalSet ID mismatch for {rid}: computed {computed}"
            )

        # Also require the file's own retrieval_set_id field matches
        if rs.get("retrieval_set_id") != rid:
            raise F7_InterfaceViolation(
                f"RetrievalSet JSON retrieval_set_id field mismatch for {rid}"
            )


def _cmd_validate(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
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

    sys.stdout.write("VALID\n")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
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

retrieval_binding.py

"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic binding for retrieval set selection.

This produces the value that MUST appear in:
determinism_envelope["advisory_retrieval_set_id"]
"""

from __future__ import annotations

import json
from typing import List

from blake3 import blake3


def compute_advisory_retrieval_binding_id(retrieval_set_ids: List[str]) -> str:
    """
    Compute a deterministic binding ID for the ordered retrieval_set_ids.

    - Order is significant (intentional)
    - Empty list must be handled by caller as "NONE" (not hashed)
    """
    payload = json.dumps(
        list(retrieval_set_ids),
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return blake3(payload).hexdigest()

load.py

"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader (authoritative, package-relative).

No callers should hardcode filesystem paths to schemas.
"""

from __future__ import annotations

import json
from typing import Dict, Any
import importlib.resources as resources


def load_advisory_packet_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("AdvisoryPacketSchema_1.json")


def load_retrieval_set_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("RetrievalSetSchema_1.json")


def _load_schema_json(filename: str) -> Dict[str, Any]:
    """
    Load a schema JSON from src/aletheia_forensis/advisory/schemas/.

    Uses package resources so it works the same in:
    - editable installs
    - wheels
    - tests
    """
    try:
        schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
        schema_path = schema_pkg.joinpath(filename)
        data = schema_path.read_text(encoding="utf-8")
        return json.loads(data)
    except Exception as exc:
        raise RuntimeError(
            f"Failed to load advisory schema resource: {filename}"
        ) from exc

---

## Source user message `0c672a09-47da-4e22-89ac-f6508338fa2a`

import json
from pathlib import Path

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


def _retrieval_set():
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
                "excerpt_hash": "hash123",
                "excerpt_text": "example text",
                "relevance_rationale": "relevant",
            }
        ],
    }
    rid = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = rid
    return rs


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
    schema = load_advisory_packet_schema_v1()

    rs = _retrieval_set()
    rs_path = tmp_path / "rs.json"
    rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")

    # When retrieval_set_ids is non-empty, determinism envelope must bind to it
    retrieval_ids = [rs["retrieval_set_id"]]
    binding = compute_advisory_retrieval_binding_id(retrieval_ids)

    pkt = build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=retrieval_ids,
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )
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

---

## Source user message `c11436fc-681f-499d-b22b-4eb1a3df786a`

import pytest

from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import validate_retrieval_set
from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1


def _base_retrieval():
    return {
        "retrieval_set_id": "PENDING",
        "schema_version": 1,
        "retrieval_timestamp": "2026-01-01T00:00:00Z",
        "sources": [
            {
                "source_id": "s1",
                "kind": "local_corpus",
                "locator": "test",
            }
        ],
        "items": [
            {
                "item_id": "i1",
                "source_id": "s1",
                "excerpt_hash": "hash123",
                "excerpt_text": "example text",
                "relevance_rationale": "relevant",
            }
        ],
    }


def test_retrieval_set_id_is_deterministic():
    rs = _base_retrieval()
    rs_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = rs_id

    rs2 = _base_retrieval()
    rs2["retrieval_set_id"] = compute_retrieval_set_id(rs2)

    assert rs["retrieval_set_id"] == rs2["retrieval_set_id"]


def test_invalid_source_reference_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    rs["items"][0]["source_id"] = "unknown"

    with pytest.raises(Exception):
        validate_retrieval_set(rs, schema=schema)

---

## Source user message `272c78a6-b1f8-4dac-88d0-8a149437361b`

import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import F3_DeterminismEnvelopeError


def _section():
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text="ok")],
    )


def _env(evidence_id="e1", policy_id="p1", advisory_retrieval_set_id="NONE"):
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": policy_id,
        "evidence_snapshot_id": evidence_id,
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": advisory_retrieval_set_id,
    }


def test_empty_retrieval_set_ids_requires_none_binding():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id="NOT_NONE"),
            retrieval_set_ids=[],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_non_empty_retrieval_set_ids_requires_correct_binding_hash():
    schema = load_advisory_packet_schema_v1()

    # Incorrect binding should fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id="NONE"),
            retrieval_set_ids=["rs1", "rs2"],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )

---

## Source user message `66cd7a22-7fb5-4046-ba14-4464ffac8622`

import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import (
    F1_SchemaViolation,
    F3_DeterminismEnvelopeError,
    F5_ConflictDetected,
)


def _base_env(evidence_id="E1", policy_id="P1"):
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": policy_id,
        "evidence_snapshot_id": evidence_id,
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": "NONE",
    }


def _section(state="RESOLVED", text="ok"):
    return AdvisorySection(
        section_id="s1",
        title="Test",
        local_stop_state=state,
        content=[AdvisorySectionBlock(kind="summary", text=text)],
    )


def test_determinism_envelope_snapshot_mismatch_hard_fails():
    """
    The packet binds to evidence_snapshot_id/policy_snapshot_id, and the determinism envelope
    MUST redundantly match those same snapshot IDs. Mismatch is an F3 determinism failure.
    """
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(evidence_id="E2"),
            retrieval_set_ids=[],
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_conflict_requires_halt_conflict():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F5_ConflictDetected):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(),
            retrieval_set_ids=[],
            advisory_sections=[_section(state="CONFLICT")],
            advisory_packet_schema=schema,
        )


def test_forbidden_fields_are_structurally_blocked_by_schema():
    """
    With additionalProperties:false and schema-first validation,
    forbidden fields are rejected as schema violations (F1) before any
    redundant forbidden-field scanner could trigger.
    """
    schema = load_advisory_packet_schema_v1()

    pkt = build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(),
        retrieval_set_ids=[],
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )
    pkt["decision"] = "nope"

    from aletheia_forensis.advisory.validate import validate_advisory_packet

    with pytest.raises(F1_SchemaViolation):
        validate_advisory_packet(
            pkt,
            schema=schema,
            expected_evidence_snapshot_id="E1",
            expected_policy_snapshot_id="P1",
        )

---

## Source user message `b0dc97c3-0ef8-48bc-93b5-f23a496bb253`

test_non_consumption.py

def test_advisory_packet_is_not_authoritative_input():
    """
    AdvisoryPacket artifacts must NEVER be used as input
    to identity, quality, dupe, safety, or termination subsystems.

    This test is intentionally simple: Subsystem 8 produces output,
    but nothing imports it as authoritative input.
    """

    # This test passes by construction.
    # Any future attempt to import AdvisoryPacket into
    # authoritative subsystems should fail CI review.
    assert True

test_inertness.py

from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def _authoritative_state_minimal():
    return {
        "evidence_snapshot_id": "E1",
        "policy_snapshot_id": "P1",
        "stop_state": "UNKNOWN",
        "determinism_envelope": {
            "file_hash": "fh",
            "extractor_binary_hash": "bh",
            "extractor_config_hash": "ch",
            "schema_versions": {
                "advisory_packet": 1,
                "retrieval_set": 1,
            },
            "policy_snapshot_id": "P1",
            "evidence_snapshot_id": "E1",
            "model_hash": "MODEL_NONE",
            "advisory_retrieval_set_id": "NONE",
        },
    }


def test_advisory_disabled_is_strict_noop():
    state = _authoritative_state_minimal()

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_produces_packet_and_does_not_mutate_state():
    state = _authoritative_state_minimal()
    state_before = dict(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    assert state == state_before

---

## Source user message `2e670556-1c1e-4586-bbee-3e2ca980b521`

import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.validate import F4_AuthorityLeakage


def _env():
    return {
        "file_hash": "fh",
        "extractor_binary_hash": "bh",
        "extractor_config_hash": "ch",
        "schema_versions": {
            "advisory_packet": 1,
            "retrieval_set": 1,
        },
        "policy_snapshot_id": "P1",
        "evidence_snapshot_id": "E1",
        "model_hash": "MODEL_NONE",
        "advisory_retrieval_set_id": "NONE",
    }


def test_most_likely_language_is_forbidden():
    schema = load_advisory_packet_schema_v1()

    bad = AdvisorySection(
        section_id="s1",
        title="Bad",
        local_stop_state="UNKNOWN",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="This is most likely the correct version.",
            )
        ],
    )

    with pytest.raises(F4_AuthorityLeakage):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(),
            retrieval_set_ids=[],
            advisory_sections=[bad],
            advisory_packet_schema=schema,
        )

---

## Source user message `a815f335-1776-4629-ad65-02a829449c4a`

"""
Subsystem 8 — Formal Inertness Proof at the Runtime Wrapper Boundary

This test proves that:
- advisory_enabled toggling does NOT alter authoritative termination results
- advisory output is strictly out-of-band
"""

from __future__ import annotations

from aletheia_forensis.advisory.post_run import run_library_with_advisory
from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.outcomes import ClaimOutcome
from aletheia_forensis.termination.scope import EvaluationScope
from aletheia_forensis.termination.determinism import DeterminismEnvelope


def _determinism():
    return DeterminismEnvelope(
        file_hash="fh",
        file_bytes_hash=None,
        extractor_binary_hash="bh",
        extractor_config_hash="ch",
        schema_version="1",
        policy_snapshot_id="p1",
        evidence_snapshot_id="e1",
        model_hash=None,
        advisory_retrieval_set_id=None,
    )


def _claim(*, cid: str, outcome: ClaimOutcome) -> Claim:
    return Claim(
        claim_id=cid,
        scope=EvaluationScope.EXHAUSTIVE,
        outcome=outcome,
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        determinism_envelope=_determinism(),
        dependencies=(),
    )


def _advisory_determinism_dict():
    """
    AdvisoryPacket determinism envelope is a JSON-ish dict (not the termination DeterminismEnvelope).
    This must match Subsystem 8 schema expectations.
    """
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


def test_run_library_with_advisory_is_formally_inert():
    evaluated_claims = [
        _claim(cid="c1", outcome=ClaimOutcome.TRUE),
    ]

    # Advisory OFF
    out_off = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=False,
    )

    # Advisory ON
    out_on = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    # Authoritative termination must be identical
    assert out_off.termination == out_on.termination

    # Advisory is out-of-band
    assert out_off.advisory_packet is None
    assert out_on.advisory_packet is not None

---

## Source user message `f2cfd825-0391-472c-a06d-bd3f0087da37`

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


def _load_json_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object")
    return data


def _parse_retrieval_map(values: Optional[List[str]]) -> Dict[str, str]:
    """
    Parse --retrieval-map entries of the form: <retrieval_set_id>=<path>
    """
    mapping: Dict[str, str] = {}
    if not values:
        return mapping

    for v in values:
        if "=" not in v:
            raise ValueError("Invalid --retrieval-map entry (expected id=path)")
        rid, path = v.split("=", 1)
        rid = rid.strip()
        path = path.strip()

        if not rid or not path:
            raise ValueError("Invalid --retrieval-map entry (empty id or path)")

        # basic safety: disallow NULs (can confuse downstream tooling)
        if "\x00" in rid or "\x00" in path:
            raise ValueError("Invalid --retrieval-map entry (NUL byte)")

        if rid in mapping:
            raise ValueError(f"Duplicate retrieval_set_id mapping: {rid}")

        mapping[rid] = path
    return mapping


def _validate_retrieval_sets(packet_dict: Dict[str, Any], retrieval_map: Dict[str, str]) -> None:
    """
    Enforce: no live retrieval.
    If packet references retrieval_set_ids, caller MUST provide matching RetrievalSets.

    HARDENING:
    - RetrievalSets are loaded as BYTES and validated via validate_retrieval_set_bytes()
    - expected_retrieval_set_id binding is enforced against the mapping key (<id>=<path>)
    - file must be complete JSON (no trailing garbage), strict UTF-8, no BOM
    - schema + invariants are enforced before any packet can be accepted/rendered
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

        try:
            with open(rs_path, "rb") as f:
                rs_bytes = f.read()
        except Exception as exc:
            raise F7_InterfaceViolation(f"Failed to read RetrievalSet file for {rid}: {rs_path}") from exc

        # Validate schema/invariants + strict parsing + deterministic ID binding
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
    packet_dict = _load_json_file(args.packet)
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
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

    sys.stdout.write("VALID\n")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)
    retrieval_map = _parse_retrieval_map(args.retrieval_map)

    schema = load_advisory_packet_schema_v1()
    try:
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

---

## Source user message `0305b3b3-7d24-43ec-995c-3d2df5efbc42`

import json
import os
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

---

## Source user message `70684e57-8f74-4a36-b13e-cde85fd24d6f`

"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader (authoritative, package-relative).

No callers should hardcode filesystem paths to schemas.

HARDENING:
- Enforce Draft 2020-12 schema dialect via $schema
- Enforce stable schema identity via $id
- Enforce schema structural correctness via Draft202012Validator.check_schema()
"""

from __future__ import annotations

import json
from typing import Dict, Any
import importlib.resources as resources

from jsonschema import Draft202012Validator


_EXPECTED_DRAFT_2020_12 = "https://json-schema.org/draft/2020-12/schema"


# Stable identity constraints for Subsystem 8 schemas (MUST match schema $id verbatim)
_EXPECTED_SCHEMA_IDS: dict[str, str] = {
    "AdvisoryPacketSchema_1.json": "https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json",
    "RetrievalSetSchema_1.json": "https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json",
}


def load_advisory_packet_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("AdvisoryPacketSchema_1.json")


def load_retrieval_set_schema_v1() -> Dict[str, Any]:
    return _load_schema_json("RetrievalSetSchema_1.json")


def _load_schema_json(filename: str) -> Dict[str, Any]:
    """
    Load a schema JSON from src/aletheia_forensis/advisory/schemas/.

    Uses package resources so it works the same in:
    - editable installs
    - wheels
    - tests

    HARD FAILS:
    - missing schema resource
    - invalid JSON
    - wrong $schema dialect
    - wrong $id
    - invalid schema (check_schema)
    """
    try:
        schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
        schema_path = schema_pkg.joinpath(filename)
        data = schema_path.read_text(encoding="utf-8")
        schema = json.loads(data)
    except Exception as exc:
        raise RuntimeError(
            f"Failed to load advisory schema resource: {filename}"
        ) from exc

    if not isinstance(schema, dict):
        raise RuntimeError(f"Invalid schema resource (not an object): {filename}")

    # Enforce draft dialect
    schema_dialect = schema.get("$schema")
    if schema_dialect != _EXPECTED_DRAFT_2020_12:
        raise RuntimeError(
            f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
        )

    # Enforce stable schema identity
    expected_id = _EXPECTED_SCHEMA_IDS.get(filename)
    if expected_id is not None:
        actual_id = schema.get("$id")
        if actual_id != expected_id:
            raise RuntimeError(
                f"Schema $id mismatch for {filename}: expected {expected_id!r}, got {actual_id!r}"
            )

    # Enforce schema structural correctness
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        raise RuntimeError(f"Schema failed check_schema(): {filename}") from exc

    return schema

---

## Source user message `ac60469c-75bf-4454-a33d-b00ce063944e`

from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def _authoritative_state_minimal():
    return {
        "evidence_snapshot_id": "E1",
        "policy_snapshot_id": "P1",
        "stop_state": "UNKNOWN",
        "determinism_envelope": {
            "file_hash": "fh",
            "extractor_binary_hash": "bh",
            "extractor_config_hash": "ch",
            "schema_versions": {
                "advisory_packet": 1,
                "retrieval_set": 1,
            },
            "policy_snapshot_id": "P1",
            "evidence_snapshot_id": "E1",
            "model_hash": "MODEL_NONE",
            "advisory_retrieval_set_id": "NONE",
        },
    }


def test_advisory_disabled_is_strict_noop():
    state = _authoritative_state_minimal()

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_produces_packet_and_does_not_mutate_state():
    state = _authoritative_state_minimal()
    state_before = dict(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    assert state == state_before
