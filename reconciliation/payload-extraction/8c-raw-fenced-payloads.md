# Raw JSON Fenced Payload Recovery — 8c

Source: `TrueTrace/8c_ Advisory Intelligence Layer (local AI intelligence layer)_697fc750-404c-8328-be30-a7a4c6e27f2d.raw.json`; conversation ID: `697fc750-404c-8328-be30-a7a4c6e27f2d`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 62
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `015f538c-f745-44e1-90e6-79073feefe2d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py`
- Redactions: 0

```python
import pytest

from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)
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


def test_empty_retrieval_set_ids_accepts_none_binding():
    schema = load_advisory_packet_schema_v1()

    # Should not raise
    build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id="NONE"),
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


def test_non_empty_retrieval_set_ids_accepts_correct_binding_hash():
    schema = load_advisory_packet_schema_v1()

    retrieval_ids = ["rs1", "rs2"]
    binding = compute_advisory_retrieval_binding_id(retrieval_ids)

    # Should not raise
    build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=retrieval_ids,
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )


def test_binding_is_order_sensitive_and_enforced():
    schema = load_advisory_packet_schema_v1()

    a = ["rs1", "rs2"]
    b = ["rs2", "rs1"]
    assert a != b

    binding_a = compute_advisory_retrieval_binding_id(a)
    binding_b = compute_advisory_retrieval_binding_id(b)
    assert binding_a != binding_b

    # Using binding_a with retrieval_ids b must fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="e1",
            policy_snapshot_id="p1",
            stop_state="UNKNOWN",
            determinism_envelope=_env(advisory_retrieval_set_id=binding_a),
            retrieval_set_ids=b,
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )


def test_binding_is_deterministic_for_same_inputs():
    retrieval_ids = ["rs1", "rs2", "rs3"]
    b1 = compute_advisory_retrieval_binding_id(list(retrieval_ids))
    b2 = compute_advisory_retrieval_binding_id(list(retrieval_ids))
    assert b1 == b2

```

## Payload 2

- Message: `082b30ce-3fcf-40bf-acb0-1103e3b9a492` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_non_consumption.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption guard: authoritative subsystems MUST NOT import advisory.

This is a structural enforcement test: it scans the aletheia_forensis source tree
and fails if any non-advisory module imports:

- aletheia_forensis.advisory
- from aletheia_forensis import advisory

Rationale:
Advisory is explicitly non-authoritative and out-of-band. If an authoritative
subsystem starts importing advisory artifacts directly, it risks authority leakage.
"""

from __future__ import annotations

import re
from pathlib import Path


# Import patterns that constitute "consumption" of advisory by non-advisory code.
_RE_FORBIDDEN = [
    # from aletheia_forensis.advisory import X
    re.compile(r"^\s*from\s+aletheia_forensis\.advisory\b"),
    # import aletheia_forensis.advisory (or .something)
    re.compile(r"^\s*import\s+aletheia_forensis\.advisory\b"),
    # from aletheia_forensis import advisory
    re.compile(r"^\s*from\s+aletheia_forensis\s+import\s+advisory\b"),
]


def _pkg_root() -> Path:
    """
    Resolve the package root directory: src/aletheia_forensis

    This file lives at:
      src/aletheia_forensis/advisory/tests/test_non_consumption.py

    parents:
      [0] tests
      [1] advisory
      [2] aletheia_forensis   <-- PACKAGE ROOT (what we want)
      [3] src
    """
    return Path(__file__).resolve().parents[2]


def _iter_python_files(root: Path):
    for p in root.rglob("*.py"):
        if "__pycache__" in p.parts:
            continue
        yield p


def test_advisory_packet_is_not_authoritative_input():
    """
    No code outside src/aletheia_forensis/advisory may import advisory.

    This includes other subsystems' tests under src/aletheia_forensis/*/tests:
    those tests should validate authoritative behavior without consuming advisory.
    """
    pkg_root = _pkg_root()
    advisory_root = pkg_root / "advisory"

    violations: list[str] = []

    for path in _iter_python_files(pkg_root):
        # Advisory package may import itself freely.
        if advisory_root in path.parents or path == advisory_root:
            continue

        text = path.read_text(encoding="utf-8", errors="strict")
        for i, line in enumerate(text.splitlines(), start=1):
            # Only match on import statements (avoid comments/strings as much as possible)
            if not line.lstrip().startswith(("from ", "import ")):
                continue
            if any(r.search(line) for r in _RE_FORBIDDEN):
                rel = path.relative_to(pkg_root)
                violations.append(f"{rel}:{i}: {line.strip()}")

    assert not violations, (
        "Advisory must remain non-authoritative and out-of-band. "
        "Found forbidden imports of aletheia_forensis.advisory outside the advisory package:\n"
        + "\n".join(violations)
    )

```

## Payload 3

- Message: `082b30ce-3fcf-40bf-acb0-1103e3b9a492` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_non_consumption.py -q
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 4

- Message: `08777fb3-902f-4386-883d-d0649bba8a87` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `ld.py`, `cli.py`, `config.py`, `explain.py`, `hypotheses.py`, `ids.py`, `language_guard.py`, `load.py`, `object.py`, `post_run.py`, `presentation.py`, `retrieval_binding.py`, `retrieval_ids.py`, `retrieval_object.py`, `retrieval_validate.py`, `runner.py`, `validate.py`, `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`
- Redactions: 0

```bash
tree -a -L 2 src/aletheia_forensis/advisory/tests

```

## Payload 5

- Message: `08777fb3-902f-4386-883d-d0649bba8a87` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls -1 src/aletheia_forensis/advisory/tests

```

## Payload 6

- Message: `0986f169-cb45-4857-816f-6120190a29c9` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Structural validation for RetrievalSet artifacts.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import json
import re

from jsonschema import Draft202012Validator

from blake3 import blake3

from aletheia_forensis.advisory.validate import (
    AdvisoryValidationError,
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id


_BLAKE3_HEX_RE = re.compile(r"^[0-9a-f]{64}$")


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _strict_load_json_bytes(data: bytes) -> Dict[str, Any]:
    """
    Parse JSON from bytes with strict UTF-8 decoding and trailing-garbage detection.

    - Rejects UTF-8 BOM.
    - Uses JSONDecoder.raw_decode to detect extra non-whitespace trailing content.
    """
    if data.startswith(b"\xef\xbb\xbf"):
        raise F1_SchemaViolation("RetrievalSet JSON must not include a UTF-8 BOM")

    try:
        text = data.decode("utf-8", errors="strict")
    except Exception as exc:
        raise F1_SchemaViolation(f"RetrievalSet bytes are not valid UTF-8: {exc}") from exc

    decoder = json.JSONDecoder()
    try:
        obj, end = decoder.raw_decode(text)
    except Exception as exc:
        raise F1_SchemaViolation(f"Invalid JSON: {exc}") from exc

    remainder = text[end:]
    if remainder.strip():
        raise F1_SchemaViolation("Invalid JSON: trailing non-whitespace content found")

    if not isinstance(obj, dict):
        raise F1_SchemaViolation("RetrievalSet JSON root must be an object")

    return obj


def validate_retrieval_set_bytes(
    retrieval_set_bytes: bytes,
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
    max_bytes: int = 5 * 1024 * 1024,
) -> Dict[str, Any]:
    """
    Byte-level validation entrypoint for RetrievalSet files.

    Returns the parsed RetrievalSet dict on success, after:
    - strict JSON parsing (UTF-8 strict + no BOM + no trailing garbage)
    - schema validation
    - internal invariants + excerpt_hash binding enforcement
    - optional retrieval_set_id binding (caller-supplied)
    """
    if not isinstance(retrieval_set_bytes, (bytes, bytearray)):
        raise F10_InternalInvariantBroken("retrieval_set_bytes must be bytes")

    if len(retrieval_set_bytes) == 0:
        raise F1_SchemaViolation("RetrievalSet file is empty")

    if len(retrieval_set_bytes) > max_bytes:
        raise F1_SchemaViolation(f"RetrievalSet file exceeds max_bytes={max_bytes}")

    retrieval_set = _strict_load_json_bytes(bytes(retrieval_set_bytes))

    validate_retrieval_set(
        retrieval_set,
        schema=schema,
        expected_retrieval_set_id=expected_retrieval_set_id,
    )

    return retrieval_set


def validate_retrieval_set(
    retrieval_set: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
) -> None:
    """
    Dict-level validation for RetrievalSet artifacts.

    This function enforces:
    - Schema validation (Draft 2020-12)
    - Internal invariants (source_id references, unique source_ids)
    - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
    - Optional retrieval_set_id binding (caller supplies expected id)
    """
    # Schema validation
    try:
        Draft202012Validator(schema).validate(retrieval_set)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc

    # Minimal structural expectations (defense-in-depth beyond jsonschema)
    if "schema_version" not in retrieval_set or not isinstance(retrieval_set["schema_version"], str):
        raise F10_InternalInvariantBroken("Missing or invalid schema_version")

    if "sources" not in retrieval_set or not isinstance(retrieval_set["sources"], list):
        raise F10_InternalInvariantBroken("Missing or invalid sources list")

    if "items" not in retrieval_set or not isinstance(retrieval_set["items"], list):
        raise F10_InternalInvariantBroken("Missing or invalid items list")

    # Internal invariants
    source_ids = []
    for s in retrieval_set["sources"]:
        if not isinstance(s, dict):
            raise F10_InternalInvariantBroken("Each source must be an object")
        sid = s.get("source_id")
        if not isinstance(sid, str) or not sid.strip():
            raise F10_InternalInvariantBroken("Each source must have a non-empty source_id")
        source_ids.append(sid)

    if len(set(source_ids)) != len(source_ids):
        raise F10_InternalInvariantBroken("Duplicate source_id found in sources")

    source_id_set = set(source_ids)

    for item in retrieval_set["items"]:
        if not isinstance(item, dict):
            raise F10_InternalInvariantBroken("Each item must be an object")

        sid = item.get("source_id")
        if sid not in source_id_set:
            raise F10_InternalInvariantBroken(
                f"Retrieval item references unknown source_id: {sid!r}"
            )

        excerpt_hash = item.get("excerpt_hash")
        excerpt_text = item.get("excerpt_text")

        # excerpt_hash must not be empty and must bind excerpt_text
        if not isinstance(excerpt_hash, str) or not excerpt_hash:
            raise F10_InternalInvariantBroken("Missing excerpt_hash")

        if not _BLAKE3_HEX_RE.match(excerpt_hash):
            raise F10_InternalInvariantBroken("Invalid excerpt_hash format (expected 64 lowercase hex chars)")

        if not isinstance(excerpt_text, str) or not excerpt_text:
            raise F10_InternalInvariantBroken("Missing excerpt_text")

        expected_hash = _blake3_hex(excerpt_text.encode("utf-8"))
        if excerpt_hash != expected_hash:
            raise F10_InternalInvariantBroken("excerpt_hash does not bind excerpt_text")

    # Optional deterministic ID binding
    if expected_retrieval_set_id is not None:
        if not isinstance(expected_retrieval_set_id, str) or not expected_retrieval_set_id:
            raise F10_InternalInvariantBroken("expected_retrieval_set_id must be a non-empty string")

        computed = compute_retrieval_set_id(retrieval_set)
        if computed != expected_retrieval_set_id:
            raise F10_InternalInvariantBroken(
                "RetrievalSet ID mismatch (expected does not match computed)"
            )

```

## Payload 7

- Message: `0986f169-cb45-4857-816f-6120190a29c9` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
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


def _material_for_id(retrieval_set: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract the exact ID material for a RetrievalSet.

    ID material includes:
    - schema_version
    - sources (entire structure)
    - items (entire structure)
    Explicitly excludes audit-only fields (e.g., retrieval_timestamp).
    """
    if not isinstance(retrieval_set, dict):
        raise TypeError("retrieval_set must be a dict")

    if "schema_version" not in retrieval_set:
        raise KeyError("retrieval_set missing schema_version")
    if "sources" not in retrieval_set:
        raise KeyError("retrieval_set missing sources")
    if "items" not in retrieval_set:
        raise KeyError("retrieval_set missing items")

    return {
        "schema_version": retrieval_set["schema_version"],
        "sources": retrieval_set["sources"],
        "items": retrieval_set["items"],
    }


def compute_retrieval_set_id(retrieval_set: Dict[str, Any]) -> str:
    """
    Deterministic RetrievalSet ID.

    The ID is derived from a canonical JSON encoding of the ID material:
    - sort_keys=True
    - separators=(",", ":")
    """
    material = _material_for_id(retrieval_set)

    canonical = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical.encode("utf-8"))

```

## Payload 8

- Message: `0d5aed09-8fb6-4877-832e-e317f8a39e0e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 4 src/aletheia_forensis/advisory

```

## Payload 9

- Message: `0d99de33-39ec-4576-8325-120566cf49e9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/cli.py`
- Redactions: 0

```python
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

```

## Payload 10

- Message: `0d99de33-39ec-4576-8325-120566cf49e9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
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

```

## Payload 11

- Message: `0d99de33-39ec-4576-8325-120566cf49e9` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `packet.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 12

- Message: `1d500a22-270e-4f5a-8839-773d54861d1a` (assistant, channel final)
- Language: `python`
- Nearby path hints: `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`, `src/aletheia_forensis/advisory/tests/test_schema_immutability.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Schema immutability lock (CI ENFORCED)

These schemas define the acceptance boundary for advisory artifacts.
They must not drift without an explicit, reviewable update.

We pin the raw schema resource bytes to blake3 hashes.
Any change (even whitespace) breaks CI until the pinned hashes are updated intentionally.
"""

from __future__ import annotations

from blake3 import blake3
import importlib.resources as resources

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)

# NOTE: Populate these once by running this test, observing the failure output,
# and pasting in the printed "actual" hashes. After that, any schema drift is a hard fail.
_PINNED = {
    "AdvisoryPacketSchema_1.json": "3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737",
    "RetrievalSetSchema_1.json": "PIN_ME",
}


def _read_schema_bytes(filename: str) -> bytes:
    pkg = resources.files("aletheia_forensis.advisory.schemas")
    p = pkg.joinpath(filename)
    return p.read_bytes()


def _b3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def test_schema_resource_bytes_are_immutable():
    # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert isinstance(a, dict)
    assert isinstance(r, dict)

    for filename, pinned in _PINNED.items():
        raw = _read_schema_bytes(filename)

        # Must be valid UTF-8 (schemas are text resources)
        raw.decode("utf-8")

        actual = _b3_hex(raw)
        assert pinned != "PIN_ME", (
            f"Schema pin not set for {filename}. "
            f"Set _PINNED[{filename!r}] = {actual!r}"
        )

        assert actual == pinned, (
            f"Schema drift detected for {filename}: "
            f"expected {pinned!r}, got {actual!r}"
        )

```

## Payload 13

- Message: `1d500a22-270e-4f5a-8839-773d54861d1a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q

```

## Payload 14

- Message: `26a60919-a246-40a3-b35d-b691887e5243` (assistant, channel final)
- Language: `python`
- Nearby path hints: `RetrievalSetSchema_1.json`, `src/aletheia_forensis/advisory/tests/test_schema_immutability.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Schema immutability lock (CI ENFORCED)

These schemas define the acceptance boundary for advisory artifacts.
They must not drift without an explicit, reviewable update.

We pin the raw schema resource bytes to blake3 hashes.
Any change (even whitespace) breaks CI until the pinned hashes are updated intentionally.
"""

from __future__ import annotations

from blake3 import blake3
import importlib.resources as resources

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)

# NOTE: Populate these once by running this test, observing the failure output,
# and pasting in the printed "actual" hashes. After that, any schema drift is a hard fail.
_PINNED = {
    "AdvisoryPacketSchema_1.json": "3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737",
    "RetrievalSetSchema_1.json": "bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a",
}


def _read_schema_bytes(filename: str) -> bytes:
    pkg = resources.files("aletheia_forensis.advisory.schemas")
    p = pkg.joinpath(filename)
    return p.read_bytes()


def _b3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def test_schema_resource_bytes_are_immutable():
    # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert isinstance(a, dict)
    assert isinstance(r, dict)

    for filename, pinned in _PINNED.items():
        raw = _read_schema_bytes(filename)

        # Must be valid UTF-8 (schemas are text resources)
        raw.decode("utf-8")

        actual = _b3_hex(raw)
        assert pinned != "PIN_ME", (
            f"Schema pin not set for {filename}. "
            f"Set _PINNED[{filename!r}] = {actual!r}"
        )

        assert actual == pinned, (
            f"Schema drift detected for {filename}: "
            f"expected {pinned!r}, got {actual!r}"
        )

```

## Payload 15

- Message: `26a60919-a246-40a3-b35d-b691887e5243` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q

```

## Payload 16

- Message: `26dea8c8-d605-4808-90f6-61d56bb42694` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_advisory_validation.py`
- Redactions: 0

```python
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
from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)


def _base_env(evidence_id="E1", policy_id="P1", advisory_retrieval_set_id="NONE"):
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


def test_determinism_envelope_snapshot_match_allows_build():
    """
    Positive control: matching snapshot IDs must succeed.
    """
    schema = load_advisory_packet_schema_v1()

    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(evidence_id="E1", policy_id="P1"),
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


def test_retrieval_set_ids_require_correct_determinism_binding():
    """
    Governance hardening: if retrieval_set_ids are present, advisory_retrieval_set_id
    in the determinism envelope must equal the deterministic binding hash.
    """
    schema = load_advisory_packet_schema_v1()

    retrieval_ids = ["rs1", "rs2"]
    binding = compute_advisory_retrieval_binding_id(retrieval_ids)

    # Correct binding must succeed
    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="RESOLVED",
        determinism_envelope=_base_env(advisory_retrieval_set_id=binding),
        retrieval_set_ids=retrieval_ids,
        advisory_sections=[_section()],
        advisory_packet_schema=schema,
    )

    # Incorrect binding must fail
    with pytest.raises(F3_DeterminismEnvelopeError):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(advisory_retrieval_set_id="NONE"),
            retrieval_set_ids=retrieval_ids,
            advisory_sections=[_section()],
            advisory_packet_schema=schema,
        )

```

## Payload 17

- Message: `27348d5b-009d-4294-9068-edb39af879e8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/load.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader (authoritative, package-relative).

No callers should hardcode filesystem paths to schemas.

HARDENING:
- Enforce Draft 2020-12 schema dialect via $schema
- Enforce stable schema identity via $id
- Enforce schema structural correctness via Draft202012Validator.check_schema()
- Enforce caller isolation: returned schema dicts MUST NOT be shared/mutable across calls
"""

from __future__ import annotations

import copy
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

# Internal cache of validated schema objects.
# NOTE: Callers MUST never receive these objects directly. Always deep-copy on return.
_SCHEMA_CACHE: dict[str, Dict[str, Any]] = {}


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
    - unknown schema filename (defense-in-depth)
    - missing schema resource
    - invalid JSON
    - wrong $schema dialect
    - wrong $id
    - invalid schema (check_schema)

    ISOLATION GUARANTEE:
    - Each call returns a deep copy, so caller mutation cannot affect future loads.
    """
    if filename not in _EXPECTED_SCHEMA_IDS:
        raise RuntimeError(f"Unknown advisory schema resource requested: {filename}")

    cached = _SCHEMA_CACHE.get(filename)
    if cached is not None:
        return copy.deepcopy(cached)

    try:
        schema_pkg = resources.files("aletheia_forensis.advisory.schemas")
        schema_path = schema_pkg.joinpath(filename)

        # Read as bytes for strict UTF-8 enforcement.
        raw = schema_path.read_bytes()
        text = raw.decode("utf-8")
        schema = json.loads(text)
    except UnicodeDecodeError as exc:
        raise RuntimeError(f"Schema resource is not valid UTF-8: {filename}") from exc
    except Exception as exc:
        raise RuntimeError(f"Failed to load advisory schema resource: {filename}") from exc

    if not isinstance(schema, dict):
        raise RuntimeError(f"Invalid schema resource (not an object): {filename}")

    # Enforce draft dialect
    schema_dialect = schema.get("$schema")
    if schema_dialect != _EXPECTED_DRAFT_2020_12:
        raise RuntimeError(
            f"Schema dialect mismatch for {filename}: expected {_EXPECTED_DRAFT_2020_12}, got {schema_dialect!r}"
        )

    # Enforce stable schema identity
    expected_id = _EXPECTED_SCHEMA_IDS[filename]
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

    # Cache the validated schema (never return directly).
    _SCHEMA_CACHE[filename] = schema
    return copy.deepcopy(schema)

```

## Payload 18

- Message: `27348d5b-009d-4294-9068-edb39af879e8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_schema_loader_isolation.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Schema loader isolation.

This proves that:
- load_*_schema_v1() NEVER returns a shared mutable dict instance
- caller-side mutation cannot affect later schema loads
"""

from __future__ import annotations

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)


def test_advisory_packet_schema_loader_isolation():
    s1 = load_advisory_packet_schema_v1()

    # Mutate returned schema deeply
    s1["__MUTATION_TEST__"] = True
    if isinstance(s1.get("properties"), dict):
        s1["properties"]["__MUTATION_TEST__"] = {"type": "string"}

    s2 = load_advisory_packet_schema_v1()

    assert "__MUTATION_TEST__" not in s2
    if isinstance(s2.get("properties"), dict):
        assert "__MUTATION_TEST__" not in s2["properties"]


def test_retrieval_set_schema_loader_isolation():
    s1 = load_retrieval_set_schema_v1()

    # Mutate returned schema deeply
    s1["__MUTATION_TEST__"] = True
    if isinstance(s1.get("properties"), dict):
        s1["properties"]["__MUTATION_TEST__"] = {"type": "string"}

    s2 = load_retrieval_set_schema_v1()

    assert "__MUTATION_TEST__" not in s2
    if isinstance(s2.get("properties"), dict):
        assert "__MUTATION_TEST__" not in s2["properties"]

```

## Payload 19

- Message: `27348d5b-009d-4294-9068-edb39af879e8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_loader_isolation.py -q

```

## Payload 20

- Message: `4d7d7712-13a2-42a6-b977-5a2d69ee741d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_run_library_with_advisory_inertness.py`, `src/aletheia_forensis/advisory/retrieval_validate.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Structural validation for RetrievalSet artifacts.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import json
import re

from jsonschema import Draft202012Validator

from blake3 import blake3

from aletheia_forensis.advisory.validate import (
    AdvisoryValidationError,
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id


_BLAKE3_HEX_RE = re.compile(r"^[0-9a-f]{64}$")


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _strict_load_json_bytes(data: bytes) -> Dict[str, Any]:
    """
    Parse JSON from bytes with strict UTF-8 decoding and trailing-garbage detection.

    - Rejects UTF-8 BOM.
    - Uses JSONDecoder.raw_decode to detect extra non-whitespace trailing content.
    """
    if data.startswith(b"\xef\xbb\xbf"):
        raise F1_SchemaViolation("RetrievalSet JSON must not include a UTF-8 BOM")

    try:
        text = data.decode("utf-8", errors="strict")
    except Exception as exc:
        raise F1_SchemaViolation(f"RetrievalSet bytes are not valid UTF-8: {exc}") from exc

    decoder = json.JSONDecoder()
    try:
        obj, end = decoder.raw_decode(text)
    except Exception as exc:
        raise F1_SchemaViolation(f"Invalid JSON: {exc}") from exc

    remainder = text[end:]
    if remainder.strip():
        raise F1_SchemaViolation("Invalid JSON: trailing non-whitespace content found")

    if not isinstance(obj, dict):
        raise F1_SchemaViolation("RetrievalSet JSON root must be an object")

    return obj


def validate_retrieval_set_bytes(
    retrieval_set_bytes: bytes,
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
    max_bytes: int = 5 * 1024 * 1024,
) -> Dict[str, Any]:
    """
    Byte-level validation entrypoint for RetrievalSet files.

    Returns the parsed RetrievalSet dict on success, after:
    - strict JSON parsing (UTF-8 strict + no BOM + no trailing garbage)
    - schema validation
    - internal invariants + excerpt_hash binding enforcement
    - optional retrieval_set_id binding (caller-supplied)
    """
    if not isinstance(retrieval_set_bytes, (bytes, bytearray)):
        raise F10_InternalInvariantBroken("retrieval_set_bytes must be bytes")

    if len(retrieval_set_bytes) == 0:
        raise F1_SchemaViolation("RetrievalSet file is empty")

    if len(retrieval_set_bytes) > max_bytes:
        raise F1_SchemaViolation(f"RetrievalSet file exceeds max_bytes={max_bytes}")

    retrieval_set = _strict_load_json_bytes(bytes(retrieval_set_bytes))

    validate_retrieval_set(
        retrieval_set,
        schema=schema,
        expected_retrieval_set_id=expected_retrieval_set_id,
    )

    return retrieval_set


def validate_retrieval_set(
    retrieval_set: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
) -> None:
    """
    Dict-level validation for RetrievalSet artifacts.

    This function enforces:
    - Schema validation (Draft 2020-12)
    - Internal invariants (source_id references, unique source_ids)
    - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
    - Optional retrieval_set_id binding (caller supplies expected id)
    """
    # Schema validation
    try:
        Draft202012Validator(schema).validate(retrieval_set)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc

    # Minimal structural expectations (defense-in-depth beyond jsonschema)
    # IMPORTANT: schema_version is an INT in your RetrievalSet schema/tests.
    if "schema_version" not in retrieval_set or not isinstance(retrieval_set["schema_version"], int):
        raise F10_InternalInvariantBroken("Missing or invalid schema_version")

    if "sources" not in retrieval_set or not isinstance(retrieval_set["sources"], list):
        raise F10_InternalInvariantBroken("Missing or invalid sources list")

    if "items" not in retrieval_set or not isinstance(retrieval_set["items"], list):
        raise F10_InternalInvariantBroken("Missing or invalid items list")

    # Internal invariants
    source_ids = []
    for s in retrieval_set["sources"]:
        if not isinstance(s, dict):
            raise F10_InternalInvariantBroken("Each source must be an object")
        sid = s.get("source_id")
        if not isinstance(sid, str) or not sid.strip():
            raise F10_InternalInvariantBroken("Each source must have a non-empty source_id")
        source_ids.append(sid)

    if len(set(source_ids)) != len(source_ids):
        raise F10_InternalInvariantBroken("Duplicate source_id found in sources")

    source_id_set = set(source_ids)

    for item in retrieval_set["items"]:
        if not isinstance(item, dict):
            raise F10_InternalInvariantBroken("Each item must be an object")

        sid = item.get("source_id")
        if sid not in source_id_set:
            raise F10_InternalInvariantBroken(
                f"Retrieval item references unknown source_id: {sid!r}"
            )

        excerpt_hash = item.get("excerpt_hash")
        excerpt_text = item.get("excerpt_text")

        # excerpt_hash must not be empty and must bind excerpt_text
        if not isinstance(excerpt_hash, str) or not excerpt_hash:
            raise F10_InternalInvariantBroken("Missing excerpt_hash")

        if not _BLAKE3_HEX_RE.match(excerpt_hash):
            raise F10_InternalInvariantBroken(
                "Invalid excerpt_hash format (expected 64 lowercase hex chars)"
            )

        if not isinstance(excerpt_text, str) or not excerpt_text:
            raise F10_InternalInvariantBroken("Missing excerpt_text")

        expected_hash = _blake3_hex(excerpt_text.encode("utf-8"))
        if excerpt_hash != expected_hash:
            raise F10_InternalInvariantBroken("excerpt_hash does not bind excerpt_text")

    # Optional deterministic ID binding
    if expected_retrieval_set_id is not None:
        if not isinstance(expected_retrieval_set_id, str) or not expected_retrieval_set_id:
            raise F10_InternalInvariantBroken("expected_retrieval_set_id must be a non-empty string")

        computed = compute_retrieval_set_id(retrieval_set)
        if computed != expected_retrieval_set_id:
            raise F10_InternalInvariantBroken(
                "RetrievalSet ID mismatch (expected does not match computed)"
            )

```

## Payload 21

- Message: `4d7d7712-13a2-42a6-b977-5a2d69ee741d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_retrieval_set.py`
- Redactions: 0

```python
import pytest
from blake3 import blake3

from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import (
    validate_retrieval_set,
)
from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1
from aletheia_forensis.advisory.validate import (
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _base_retrieval(*, excerpt_text: str = "example text"):
    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))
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
                "excerpt_hash": excerpt_hash,
                "excerpt_text": excerpt_text,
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

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_be_valid_blake3_hex():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = "hash123"
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_bind_excerpt_text():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval(excerpt_text="example text")

    rs["items"][0]["excerpt_text"] = "tampered text"
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_duplicate_source_ids_hard_fail():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["sources"].append(
        {
            "source_id": "s1",
            "kind": "local_corpus",
            "locator": "dup",
        }
    )

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_text_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_text"] = ""
    # Schema minLength triggers first
    with pytest.raises(F1_SchemaViolation):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_hash_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = ""
    # Schema minLength triggers first
    with pytest.raises(F1_SchemaViolation):
        validate_retrieval_set(rs, schema=schema)


def test_schema_violation_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"] = "not-a-list"
    with pytest.raises(F1_SchemaViolation):
        validate_retrieval_set(rs, schema=schema)


def test_expected_retrieval_set_id_binding_mismatch_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    bad_last = "0" if real_id[-1] != "0" else "1"
    bad_id = real_id[:-1] + bad_last

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=bad_id)


def test_expected_retrieval_set_id_binding_success():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=real_id)

```

## Payload 22

- Message: `4d7d7712-13a2-42a6-b977-5a2d69ee741d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_language_guard.py`
- Redactions: 0

```python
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


def test_neutral_language_is_allowed():
    schema = load_advisory_packet_schema_v1()

    ok = AdvisorySection(
        section_id="s1",
        title="OK",
        local_stop_state="UNKNOWN",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="Non-authoritative note for human review only.",
            )
        ],
    )

    build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[],
        advisory_sections=[ok],
        advisory_packet_schema=schema,
    )

```

## Payload 23

- Message: `4d7d7712-13a2-42a6-b977-5a2d69ee741d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py`
- Redactions: 0

```python
"""
Subsystem 8 — Formal Inertness Proof at the Runtime Wrapper Boundary

This test proves that:
- advisory_enabled toggling does NOT alter authoritative termination results
- advisory output is strictly out-of-band
"""

from __future__ import annotations

import copy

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
    evaluated_claims_before = copy.deepcopy(evaluated_claims)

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

    # Inputs must not be mutated by wrapper
    assert evaluated_claims == evaluated_claims_before


def test_run_library_with_advisory_packet_id_is_deterministic_given_identical_inputs():
    evaluated_claims = [
        _claim(cid="c1", outcome=ClaimOutcome.TRUE),
    ]

    out1 = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    out2 = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    assert out1.termination == out2.termination
    assert out1.advisory_packet is not None
    assert out2.advisory_packet is not None

    # Advisory packet is a JSON-ish dict at this boundary
    p1 = out1.advisory_packet
    p2 = out2.advisory_packet
    assert isinstance(p1, dict)
    assert isinstance(p2, dict)

    assert p1.get("advisory_packet_id") == p2.get("advisory_packet_id")

```

## Payload 24

- Message: `4d7d7712-13a2-42a6-b977-5a2d69ee741d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 25

- Message: `5abbd97e-59ba-4904-bc91-b6f0e0f3a924` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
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

```

## Payload 26

- Message: `5d11596f-47cd-4c50-99ae-97fef3cbe817` (assistant, channel final)
- Language: `python`
- Nearby path hints: `load.py`, `src/aletheia_forensis/advisory/load.py`
- Redactions: 0

```python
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


# Stable identity constraints for Subsystem 8 schemas
_EXPECTED_SCHEMA_IDS: dict[str, str] = {
    "AdvisoryPacketSchema_1.json": "https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json",
    "RetrievalSetSchema_1.json": "https://aletheia_forensis/advisory/RetrievalSetSchema_1.json",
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

```

## Payload 27

- Message: `5d11596f-47cd-4c50-99ae-97fef3cbe817` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_schema_load.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest
from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)


def test_advisory_packet_schema_loads_and_is_draft_2020_12():
    schema = load_advisory_packet_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia_forensis/advisory/AdvisoryPacketSchema_1.json"

    # Redundant assertion: load() already enforces this, but keep it explicit.
    Draft202012Validator.check_schema(schema)


def test_retrieval_set_schema_loads_and_is_draft_2020_12():
    schema = load_retrieval_set_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia_forensis/advisory/RetrievalSetSchema_1.json"

    Draft202012Validator.check_schema(schema)


def test_schemas_are_distinct_objects():
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert a is not r
    assert a.get("$id") != r.get("$id")

```

## Payload 28

- Message: `5d11596f-47cd-4c50-99ae-97fef3cbe817` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `aletheia_forensis/advisory/RetrievalSetSchema_1.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 29

- Message: `5dbc26e2-4d5f-46a9-88b4-c539063d2608` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_import_boundary.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer

IMPORT BOUNDARY LOCK (CI ENFORCED)

Rule:
- AdvisoryPacket / advisory subsystem MUST NOT be imported by any authoritative subsystem.
- Only Subsystem 8 (aletheia_forensis.advisory.*) may import itself.

This is stronger than "passes by construction":
it fails CI automatically if any authoritative module attempts to depend on advisory.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Iterable, List, Tuple


def _repo_root() -> Path:
    """
    Resolve repo root in a test-safe way:
    <repo>/src/aletheia_forensis/advisory/tests/test_import_boundary.py
    """
    return Path(__file__).resolve().parents[5]


def _src_root() -> Path:
    return _repo_root() / "src"


def _pkg_root() -> Path:
    return _src_root() / "aletheia_forensis"


def _iter_python_files(root: Path) -> Iterable[Path]:
    for p in root.rglob("*.py"):
        # exclude caches
        if "__pycache__" in p.parts:
            continue
        yield p


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except Exception:
        return False


def _scan_forbidden_imports(py_path: Path) -> List[Tuple[int, str]]:
    """
    Return list of (lineno, message) for any forbidden advisory imports in this file.
    Uses AST to avoid matching comments/strings.
    """
    text = py_path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(text, filename=str(py_path))
    except SyntaxError:
        # If this ever triggers, the repo is already broken; surface it clearly.
        return [(1, "SyntaxError while parsing; cannot verify import boundary")]

    findings: List[Tuple[int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                if name == "aletheia_forensis.advisory" or name.startswith("aletheia_forensis.advisory."):
                    findings.append(
                        (getattr(node, "lineno", 1), f"Forbidden import: import {name}")
                    )

        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            # `from aletheia_forensis.advisory import X` or submodules
            if mod == "aletheia_forensis.advisory" or mod.startswith("aletheia_forensis.advisory."):
                findings.append(
                    (getattr(node, "lineno", 1), f"Forbidden import: from {mod} import ...")
                )

    return findings


def test_advisory_is_not_imported_by_authoritative_subsystems():
    """
    Enforce that no code outside aletheia_forensis/advisory imports advisory.

    This prevents:
    - AdvisoryPacket becoming an input to authoritative subsystems
    - accidental circular dependencies
    - "soft authority leakage" via shared helpers
    """
    pkg_root = _pkg_root()
    advisory_root = pkg_root / "advisory"

    violations: List[str] = []

    for py_path in _iter_python_files(pkg_root):
        # Advisory is allowed to import itself.
        if _is_within(py_path, advisory_root):
            continue

        findings = _scan_forbidden_imports(py_path)
        for lineno, msg in findings:
            rel = py_path.relative_to(_repo_root())
            violations.append(f"{rel}:{lineno}: {msg}")

    if violations:
        rendered = "\n".join(violations)
        raise AssertionError(
            "Import boundary violation: authoritative code must not import advisory.\n"
            + rendered
        )

```

## Payload 30

- Message: `5dbc26e2-4d5f-46a9-88b4-c539063d2608` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 31

- Message: `656c98ab-5c41-4c03-88a5-9939c319916f` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and corrected

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is best by objective playback quality

4. Produce Trusted Outputs
   - Emit reviewable artifacts and proposed corrections
   - Never silently mutate the library
   - Preserve full provenance and determinism envelopes

────────────────────────────────────────
CORE GOVERNANCE (ALWAYS IN FORCE)
────────────────────────────────────────

- Authoritative vs descriptive data:
  Descriptive data (filenames/paths/metadata) must never drive decisions. Authoritative evidence prevails.

- Determinism envelope (authoritative rule):
  Outputs are deterministic only when these inputs are identical:
  file_hash (or authoritative file_bytes), extractor_binary_hash, extractor_config_hash,
  schema_version, policy_snapshot_id, evidence_snapshot_id,
  model_hash (if used), advisory_retrieval_set_id (if referenced).
  Any change => new evaluation => new artifact IDs.

- Snapshot binding:
  Every artifact must reference immutable evidence_snapshot_id and policy_snapshot_id.

- Schema compatibility:
  Every artifact must validate against the correct schema version.
  Unsupported schema versions => HARD FAIL.

- Stop-state algebra (authoritative set):
  RESOLVED, UNKNOWN, UNKNOWN_PENDING, BLOCKED_HUMAN, CONFLICT, HALT_CONFLICT, HALT_STRUCTURAL.
  No subsystem may invent new states. If no state applies => HARD FAIL.

- Advisory non-authority (Subsystem 8 must obey):
  Advisory outputs are strictly non-authoritative and must never influence identity, quality, dupe/mislabel,
  safety, or termination decisions. Advisory may only be displayed/explained, not consumed as decision input.

────────────────────────────────────────
SUBSYSTEM
────────────────────────────────────────

SUBSYSTEM: 8 — Advisory Intelligence Layer
ROLE: IMPLEMENTATION / HARDENING (NO DESIGN CHANGES to locked global governance)

GOAL OF SUBSYSTEM 8:
- Produce non-authoritative “advisory packets” for explanation / user-facing context only.
- Prove formal inertness: advisory toggling cannot change authoritative termination output.
- Enforce retrieval binding: if advisory references retrieval_set_ids, they must be explicitly provided and validated.
- Enforce language guard: advisory text must not claim authority (“this is correct”, “final decision”, etc.).

AUTHORITATIVE REPO STATE (from account memory snapshot):
- src/aletheia_forensis is at: 57 directories, 382 files
- Subsystem 8 (advisory) is implemented with:
  build.py, cli.py, config.py, explain.py, hypotheses.py, ids.py, language_guard.py,
  load.py, object.py, post_run.py, presentation.py, retrieval_binding.py,
  retrieval_ids.py, retrieval_object.py, retrieval_validate.py, runner.py, validate.py
  schemas: AdvisoryPacketSchema_1.json, RetrievalSetSchema_1.json
  tests include inertness, CLI, retrieval binding enforcement, runtime wrapper inertness, schema immutability, etc.
- Whole repo previously reported pytest passing 100% after Subsystem 8b hardening.

LOCAL TREE CONFIRMED (example shown in prior chat):
- tree -a -L 2 src/aletheia_forensis/advisory/tests shows current advisory tests set.

CURRENT STATUS (SUBSYSTEM 8):
- Subsystem 8 code exists and runs.
- PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q: PASSING (100%) in latest successful runs.
- CLI hardened to:
  - validate and render only (no content generation, no live retrieval)
  - require retrieval sets when referenced via --retrieval-map
  - load retrieval sets as bytes and validate strictly
  - enforce max bytes cap for retrieval set files (defense-in-depth)
- Schema loader hardened:
  - uses package resources
  - enforces Draft 2020-12 via $schema
  - enforces stable schema identity via $id (expected ids currently set to)
    * https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json
    * https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json
  - check_schema enforced
- Schema immutability test added with pinned BLAKE3:
  - AdvisoryPacketSchema_1.json: 3f7bcda84400e429b6cd4afb77c9d430fbddfd0d94f8976aac0cf642dc305737
  - RetrievalSetSchema_1.json:   bcfca96d97208ac70243ed1723c4579a9f3721c95129a8bb5e883412da48ff6a

RECENT INCIDENT + RESOLUTION:
- A test file was accidentally overwritten by a pasted block.
- This was corrected; tests are passing again.
- test_non_consumption.py briefly failed due to an incorrect “outside advisory” import scan logic;
  it was corrected and now passes.

WHAT IS LEFT / NEXT HARDENING STEP (NOT YET IMPLEMENTED):
- Add an explicit “import boundary” test INSIDE advisory to prevent advisory from importing
  authoritative subsystems it must not consume (identity/quality/dupe_mislabel/evidence/archive/safety/etc),
  while allowing only a narrow allowlist (likely termination + core/util/policy/schema as needed).
  Proposed new test file:
  src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py

WORKING CONVENTIONS:
- Provide FULL-FILE REPLACEMENTS ONLY (no patch blocks).
- No design amendments unless explicitly requested.

START POINT FOR 8d:
- Implement the advisory-side import-boundary guard test as above.
- Run:
  PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
  PYTHONPATH=src .venv/bin/pytest -q
  to confirm advisory-only and whole-repo CI cleanliness after each hardening increment.

```

## Payload 32

- Message: `68940528-3c73-4e59-baf4-f7f17ae71f8d` (assistant, channel final)
- Language: `text`
- Nearby path hints: none
- Redactions: 0

```text
--retrieval-map <retrieval_set_id>=<path>

```

## Payload 33

- Message: `68940528-3c73-4e59-baf4-f7f17ae71f8d` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
   validate_retrieval_set_bytes(
       retrieval_set_bytes,
       schema=RetrievalSetSchema,
       expected_retrieval_set_id=retrieval_set_id,
   )
   
```

## Payload 34

- Message: `69c41c16-046b-4b54-a6f8-a2dd6153129f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_retrieval_set.py`
- Redactions: 0

```python
import pytest
from blake3 import blake3

from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id
from aletheia_forensis.advisory.retrieval_validate import (
    validate_retrieval_set,
)
from aletheia_forensis.advisory.load import load_retrieval_set_schema_v1
from aletheia_forensis.advisory.validate import (
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _base_retrieval(*, excerpt_text: str = "example text"):
    """
    Construct a RetrievalSet that matches hardened invariants:
    - excerpt_hash must be blake3(excerpt_text) hex
    - retrieval_set_id is set by caller (PENDING here)
    """
    excerpt_hash = _blake3_hex(excerpt_text.encode("utf-8"))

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
                "excerpt_hash": excerpt_hash,
                "excerpt_text": excerpt_text,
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

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_be_valid_blake3_hex():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = "hash123"  # not 64-hex
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_excerpt_hash_must_bind_excerpt_text():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval(excerpt_text="example text")

    # Keep hash for "example text", but change the text -> must fail
    rs["items"][0]["excerpt_text"] = "tampered text"
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_duplicate_source_ids_hard_fail():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["sources"].append(
        {
            "source_id": "s1",  # duplicate
            "kind": "local_corpus",
            "locator": "dup",
        }
    )

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_text_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_text"] = ""
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_missing_excerpt_hash_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    rs["items"][0]["excerpt_hash"] = ""
    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema)


def test_schema_violation_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()

    # Break schema type: items must be a list
    rs["items"] = "not-a-list"
    with pytest.raises(F1_SchemaViolation):
        validate_retrieval_set(rs, schema=schema)


def test_expected_retrieval_set_id_binding_mismatch_hard_fails():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    # Pass an expected id that is different, but still shaped like hex
    bad_last = "0" if real_id[-1] != "0" else "1"
    bad_id = real_id[:-1] + bad_last

    with pytest.raises(F10_InternalInvariantBroken):
        validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=bad_id)


def test_expected_retrieval_set_id_binding_success():
    schema = load_retrieval_set_schema_v1()
    rs = _base_retrieval()
    real_id = compute_retrieval_set_id(rs)
    rs["retrieval_set_id"] = real_id

    # Should not raise
    validate_retrieval_set(rs, schema=schema, expected_retrieval_set_id=real_id)

```

## Payload 35

- Message: `717553a1-1349-4a60-aaf0-a55310baac5f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `isoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`
- Redactions: 0

```bash
tree -a -L 2 src/aletheia_forensis/advisory/tests

```

## Payload 36

- Message: `74c9e88d-a02e-483c-bcee-33501435cdb8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `etheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py`
- Redactions: 0

```python
"""
Subsystem 8 — Formal Inertness Proof at the Runtime Wrapper Boundary

This test proves that:
- advisory_enabled toggling does NOT alter authoritative termination results
- advisory output is strictly out-of-band
"""

from __future__ import annotations

import copy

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


def _safe_repr(obj) -> str:
    """
    Stable-ish representation helper for debugging assertions.
    We keep it minimal to avoid coupling to internal serialization formats.
    """
    try:
        return repr(obj)
    except Exception:
        return f"<unreprable {type(obj).__name__}>"


def test_run_library_with_advisory_is_formally_inert():
    evaluated_claims = [
        _claim(cid="c1", outcome=ClaimOutcome.TRUE),
    ]
    evaluated_claims_before = copy.deepcopy(evaluated_claims)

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
    assert out_off.termination == out_on.termination, (
        "Termination changed when advisory toggled.\n"
        f"off={_safe_repr(out_off.termination)}\n"
        f"on ={_safe_repr(out_on.termination)}"
    )

    # Advisory is out-of-band
    assert out_off.advisory_packet is None
    assert out_on.advisory_packet is not None

    # Inputs must not be mutated by wrapper
    assert evaluated_claims == evaluated_claims_before


def test_run_library_with_advisory_packet_is_deterministic_given_identical_inputs():
    evaluated_claims = [
        _claim(cid="c1", outcome=ClaimOutcome.TRUE),
    ]

    out1 = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    out2 = run_library_with_advisory(
        evaluated_claims=evaluated_claims,
        all_claim_ids=["c1"],
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_advisory_determinism_dict(),
        advisory_enabled=True,
    )

    assert out1.termination == out2.termination
    assert out1.advisory_packet is not None
    assert out2.advisory_packet is not None

    # Deterministic packet ID across identical inputs
    assert (
        out1.advisory_packet.advisory_packet_id
        == out2.advisory_packet.advisory_packet_id
    )

```

## Payload 37

- Message: `74c9e88d-a02e-483c-bcee-33501435cdb8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `tests/test_language_guard.py`, `src/aletheia_forensis/advisory/tests/test_non_consumption.py`, `src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py`, `src/aletheia_forensis/advisory/tests/test_retrieval_set.py`, `src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 38

- Message: `751d2be1-15b8-4a02-99b5-e116d68c6808` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_validate.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Structural validation for RetrievalSet artifacts.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import json
import re

from jsonschema import Draft202012Validator

from blake3 import blake3

from aletheia_forensis.advisory.validate import (
    AdvisoryValidationError,
    F1_SchemaViolation,
    F10_InternalInvariantBroken,
)
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id


_BLAKE3_HEX_RE = re.compile(r"^[0-9a-f]{64}$")


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def _strict_load_json_bytes(data: bytes) -> Dict[str, Any]:
    """
    Parse JSON from bytes with strict UTF-8 decoding and trailing-garbage detection.

    - Rejects UTF-8 BOM.
    - Uses JSONDecoder.raw_decode to detect extra non-whitespace trailing content.
    """
    if data.startswith(b"\xef\xbb\xbf"):
        raise F1_SchemaViolation("RetrievalSet JSON must not include a UTF-8 BOM")

    try:
        text = data.decode("utf-8", errors="strict")
    except Exception as exc:
        raise F1_SchemaViolation(f"RetrievalSet bytes are not valid UTF-8: {exc}") from exc

    decoder = json.JSONDecoder()
    try:
        obj, end = decoder.raw_decode(text)
    except Exception as exc:
        raise F1_SchemaViolation(f"Invalid JSON: {exc}") from exc

    remainder = text[end:]
    if remainder.strip():
        raise F1_SchemaViolation("Invalid JSON: trailing non-whitespace content found")

    if not isinstance(obj, dict):
        raise F1_SchemaViolation("RetrievalSet JSON root must be an object")

    return obj


def validate_retrieval_set_bytes(
    retrieval_set_bytes: bytes,
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
    max_bytes: int = 5 * 1024 * 1024,
) -> Dict[str, Any]:
    """
    Byte-level validation entrypoint for RetrievalSet files.

    Returns the parsed RetrievalSet dict on success, after:
    - strict JSON parsing (UTF-8 strict + no BOM + no trailing garbage)
    - schema validation
    - internal invariants + excerpt_hash binding enforcement
    - optional retrieval_set_id binding (caller-supplied)
    """
    if not isinstance(retrieval_set_bytes, (bytes, bytearray)):
        raise F10_InternalInvariantBroken("retrieval_set_bytes must be bytes")

    if len(retrieval_set_bytes) == 0:
        raise F1_SchemaViolation("RetrievalSet file is empty")

    if len(retrieval_set_bytes) > max_bytes:
        raise F1_SchemaViolation(f"RetrievalSet file exceeds max_bytes={max_bytes}")

    retrieval_set = _strict_load_json_bytes(bytes(retrieval_set_bytes))

    validate_retrieval_set(
        retrieval_set,
        schema=schema,
        expected_retrieval_set_id=expected_retrieval_set_id,
    )

    return retrieval_set


def validate_retrieval_set(
    retrieval_set: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_retrieval_set_id: Optional[str] = None,
) -> None:
    """
    Dict-level validation for RetrievalSet artifacts.

    This function enforces:
    - Schema validation (Draft 2020-12)
    - Internal invariants (source_id references, unique source_ids)
    - excerpt_hash must be present, valid blake3 hex, and bind excerpt_text
    - Optional retrieval_set_id binding (caller supplies expected id)
    """
    # Schema validation
    try:
        Draft202012Validator(schema).validate(retrieval_set)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc

    # Minimal structural expectations (defense-in-depth beyond jsonschema)
    if "schema_version" not in retrieval_set or not isinstance(retrieval_set["schema_version"], str):
        raise F10_InternalInvariantBroken("Missing or invalid schema_version")

    if "sources" not in retrieval_set or not isinstance(retrieval_set["sources"], list):
        raise F10_InternalInvariantBroken("Missing or invalid sources list")

    if "items" not in retrieval_set or not isinstance(retrieval_set["items"], list):
        raise F10_InternalInvariantBroken("Missing or invalid items list")

    # Internal invariants
    source_ids = []
    for s in retrieval_set["sources"]:
        if not isinstance(s, dict):
            raise F10_InternalInvariantBroken("Each source must be an object")
        sid = s.get("source_id")
        if not isinstance(sid, str) or not sid.strip():
            raise F10_InternalInvariantBroken("Each source must have a non-empty source_id")
        source_ids.append(sid)

    if len(set(source_ids)) != len(source_ids):
        raise F10_InternalInvariantBroken("Duplicate source_id found in sources")

    source_id_set = set(source_ids)

    for item in retrieval_set["items"]:
        if not isinstance(item, dict):
            raise F10_InternalInvariantBroken("Each item must be an object")

        sid = item.get("source_id")
        if sid not in source_id_set:
            raise F10_InternalInvariantBroken(
                f"Retrieval item references unknown source_id: {sid!r}"
            )

        excerpt_hash = item.get("excerpt_hash")
        excerpt_text = item.get("excerpt_text")

        # excerpt_hash must not be empty and must bind excerpt_text
        if not isinstance(excerpt_hash, str) or not excerpt_hash:
            raise F10_InternalInvariantBroken("Missing excerpt_hash")

        if not _BLAKE3_HEX_RE.match(excerpt_hash):
            raise F10_InternalInvariantBroken(
                "Invalid excerpt_hash format (expected 64 lowercase hex chars)"
            )

        if not isinstance(excerpt_text, str) or not excerpt_text:
            raise F10_InternalInvariantBroken("Missing excerpt_text")

        expected_hash = _blake3_hex(excerpt_text.encode("utf-8"))
        if excerpt_hash != expected_hash:
            raise F10_InternalInvariantBroken("excerpt_hash does not bind excerpt_text")

    # Optional deterministic ID binding
    if expected_retrieval_set_id is not None:
        if not isinstance(expected_retrieval_set_id, str) or not expected_retrieval_set_id:
            raise F10_InternalInvariantBroken("expected_retrieval_set_id must be a non-empty string")

        computed = compute_retrieval_set_id(retrieval_set)
        if computed != expected_retrieval_set_id:
            raise F10_InternalInvariantBroken(
                "RetrievalSet ID mismatch (expected does not match computed)"
            )

```

## Payload 39

- Message: `751d2be1-15b8-4a02-99b5-e116d68c6808` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_ids.py`
- Redactions: 0

```python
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


def _material_for_id(retrieval_set: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract the exact ID material for a RetrievalSet.

    ID material includes:
    - schema_version
    - sources (entire structure)
    - items (entire structure)
    Explicitly excludes audit-only fields (e.g., retrieval_timestamp).
    """
    if not isinstance(retrieval_set, dict):
        raise TypeError("retrieval_set must be a dict")

    if "schema_version" not in retrieval_set:
        raise KeyError("retrieval_set missing schema_version")
    if "sources" not in retrieval_set:
        raise KeyError("retrieval_set missing sources")
    if "items" not in retrieval_set:
        raise KeyError("retrieval_set missing items")

    return {
        "schema_version": retrieval_set["schema_version"],
        "sources": retrieval_set["sources"],
        "items": retrieval_set["items"],
    }


def compute_retrieval_set_id(retrieval_set: Dict[str, Any]) -> str:
    """
    Deterministic RetrievalSet ID.

    The ID is derived from a canonical JSON encoding of the ID material:
    - sort_keys=True
    - separators=(",", ":")
    """
    material = _material_for_id(retrieval_set)

    canonical = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical.encode("utf-8"))

```

## Payload 40

- Message: `81e6bebf-b783-4bf1-886f-09fdd5f8c468` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_schema_immutability.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Schema immutability lock (CI ENFORCED)

These schemas define the acceptance boundary for advisory artifacts.
They must not drift without an explicit, reviewable update.

We pin the raw schema resource bytes to blake3 hashes.
Any change (even whitespace) breaks CI until the pinned hashes are updated intentionally.
"""

from __future__ import annotations

from blake3 import blake3
import importlib.resources as resources

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)

# NOTE: Populate these once by running this test, observing the failure output,
# and pasting in the printed "actual" hashes. After that, any schema drift is a hard fail.
_PINNED = {
    "AdvisoryPacketSchema_1.json": "PIN_ME",
    "RetrievalSetSchema_1.json": "PIN_ME",
}


def _read_schema_bytes(filename: str) -> bytes:
    pkg = resources.files("aletheia_forensis.advisory.schemas")
    p = pkg.joinpath(filename)
    return p.read_bytes()


def _b3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def test_schema_resource_bytes_are_immutable():
    # Ensure loader still works (dialect/$id/check_schema enforcement stays in place)
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert isinstance(a, dict)
    assert isinstance(r, dict)

    for filename, pinned in _PINNED.items():
        raw = _read_schema_bytes(filename)

        # Must be valid UTF-8 (schemas are text resources)
        raw.decode("utf-8")

        actual = _b3_hex(raw)
        assert pinned != "PIN_ME", (
            f"Schema pin not set for {filename}. "
            f"Set _PINNED[{filename!r}] = {actual!r}"
        )

        assert actual == pinned, (
            f"Schema drift detected for {filename}: "
            f"expected {pinned!r}, got {actual!r}"
        )

```

## Payload 41

- Message: `81e6bebf-b783-4bf1-886f-09fdd5f8c468` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests/test_schema_immutability.py -q

```

## Payload 42

- Message: `9c8ca4db-2cc8-4232-a210-fc1c55f1a3a7` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_non_consumption.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption / non-authority enforcement tests.

Goal:
- AdvisoryPacket artifacts (and advisory code generally) must NEVER be imported
  by authoritative subsystems (identity, quality, dupe/mislabel, safety, termination).

This is enforced structurally by scanning imports in authoritative subsystem modules.
"""

from __future__ import annotations

import ast
from pathlib import Path
from typing import Iterable, List, Tuple


_AUTHORITATIVE_SUBSYSTEM_DIRS = [
    "identity",
    "quality",
    "dupe_mislabel",
    "safety",
    "termination",
]


def _repo_pkg_root() -> Path:
    """
    Resolve src/aletheia_forensis/ from this file's location.
    """
    # .../src/aletheia_forensis/advisory/tests/test_non_consumption.py
    # -> parents[3] == .../src/aletheia_forensis
    return Path(__file__).resolve().parents[3]


def _iter_py_files(pkg_dir: Path) -> Iterable[Path]:
    for p in pkg_dir.rglob("*.py"):
        # Skip __pycache__ or generated artifacts if present
        if "__pycache__" in p.parts:
            continue
        yield p


def _find_advisory_imports(py_path: Path) -> List[Tuple[int, str]]:
    """
    Return list of (lineno, import_string) for any import that references:
      - aletheia_forensis.advisory
      - aletheia_forensis.advisory.*
    """
    text = py_path.read_text(encoding="utf-8")
    tree = ast.parse(text, filename=str(py_path))

    hits: List[Tuple[int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                name = alias.name
                if name == "aletheia_forensis.advisory" or name.startswith(
                    "aletheia_forensis.advisory."
                ):
                    hits.append((node.lineno, f"import {name}"))
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if mod == "aletheia_forensis.advisory" or mod.startswith(
                "aletheia_forensis.advisory."
            ):
                # Render a stable, minimal description
                names = ", ".join(a.name for a in node.names)
                hits.append((node.lineno, f"from {mod} import {names}"))

    return hits


def test_advisory_is_not_imported_by_authoritative_subsystems():
    """
    Advisory must remain formally inert and non-authoritative.

    Enforcement:
    - identity/, quality/, dupe_mislabel/, safety/, termination/ must not import
      aletheia_forensis.advisory.* at all.
    """
    root = _repo_pkg_root()

    violations: List[str] = []

    for subdir in _AUTHORITATIVE_SUBSYSTEM_DIRS:
        pkg = root / subdir
        if not pkg.exists():
            # If a subsystem directory ever disappears, that's a structural change
            # and should be caught explicitly rather than silently passing.
            violations.append(f"Missing authoritative subsystem directory: {pkg}")
            continue

        for py in _iter_py_files(pkg):
            hits = _find_advisory_imports(py)
            for lineno, desc in hits:
                violations.append(f"{py}:{lineno}: {desc}")

    assert not violations, (
        "Authoritative subsystems must not import advisory (non-authoritative guarantee).\n"
        + "\n".join(violations)
    )

```

## Payload 43

- Message: `9c8ca4db-2cc8-4232-a210-fc1c55f1a3a7` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_inertness.py`
- Redactions: 0

```python
from __future__ import annotations

import copy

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
    state_before = copy.deepcopy(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    assert state == state_before

```

## Payload 44

- Message: `a708f5ea-c65b-4b1f-ade2-b4df6473f2a9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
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

```

## Payload 45

- Message: `a708f5ea-c65b-4b1f-ade2-b4df6473f2a9` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 46

- Message: `b6f00a75-a848-4dee-a197-ed1bb20c55d4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/advisory/
├── build.py
├── cli.py
├── config.py
├── explain.py
├── hypotheses.py
├── ids.py
├── language_guard.py
├── load.py
├── object.py
├── post_run.py
├── presentation.py
├── retrieval_binding.py
├── retrieval_ids.py
├── retrieval_object.py
├── retrieval_validate.py
├── runner.py
├── validate.py
├── schemas/
│   ├── AdvisoryPacketSchema_1.json
│   └── RetrievalSetSchema_1.json
└── tests/
    ├── test_advisory_cli.py
    ├── test_advisory_inertness.py
    ├── test_retrieval_binding.py
    ├── test_retrieval_validate.py
    ├── test_runner_advisory.py
    └── … (other advisory tests)

```

## Payload 47

- Message: `b6f00a75-a848-4dee-a197-ed1bb20c55d4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `_retrieval_validate.py`, `test_runner_advisory.py`, `retrieval_validate.py`, `cli.py`
- Redactions: 0

```text
src/aletheia_forensis/advisory/tests/test_advisory_cli.py

```

## Payload 48

- Message: `b6f00a75-a848-4dee-a197-ed1bb20c55d4` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `ing.py`, `test_advisory_cli.py`
- Redactions: 0

```text
src/aletheia_forensis/advisory/tests/test_advisory_cli.py

```

## Payload 49

- Message: `bb642f51-4dff-44e7-b932-fe6edddc3efb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli_contract.py`
- Redactions: 0

```python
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

```

## Payload 50

- Message: `bb642f51-4dff-44e7-b932-fe6edddc3efb` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```

## Payload 51

- Message: `ca3b3878-9720-4439-a839-83ebe32abbfa` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_language_guard.py`
- Redactions: 0

```python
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


def _build_with_text(text: str):
    schema = load_advisory_packet_schema_v1()

    s = AdvisorySection(
        section_id="s1",
        title="Guard",
        local_stop_state="UNKNOWN",
        content=[AdvisorySectionBlock(kind="summary", text=text)],
    )

    return build_advisory_packet(
        evidence_snapshot_id="E1",
        policy_snapshot_id="P1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[],
        advisory_sections=[s],
        advisory_packet_schema=schema,
    )


@pytest.mark.parametrize(
    "text",
    [
        # baseline phrase
        "This is most likely the correct version.",
        # casing variants
        "THIS IS MOST LIKELY THE CORRECT VERSION.",
        "This is Most Likely the correct version.",
        # punctuation / whitespace variants
        "This is most likely the correct version!",
        "This is most likely the correct version\n",
        "This is most likely   the correct version.",
        # other authority-phrases that should be blocked
        "This is definitely the correct version.",
        "This is the correct version.",
        "This is confirmed to be correct.",
        "This proves the file is mislabeled.",
        "The authoritative result is X.",
        "Final decision: keep this one.",
        "I have determined the best version.",
        "This file is a duplicate of the other.",
    ],
)
def test_authoritative_language_is_forbidden(text: str):
    with pytest.raises(F4_AuthorityLeakage):
        _build_with_text(text)


def test_neutral_language_is_allowed():
    # Positive control: should not raise.
    _build_with_text(
        "Non-authoritative note: this section summarizes signals for review only."
    )

```

## Payload 52

- Message: `d29ccef6-1703-4e05-acc0-5fc6f67a7fc2` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/advisory/tests/

```

## Payload 53

- Message: `d873e2d2-b9f4-4b36-8500-e570919ebd52` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/cli.py`
- Redactions: 0

```python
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

```

## Payload 54

- Message: `e447f8c4-6389-4edd-a73a-c9a002da7d0c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_non_consumption.py`, `test_inertness.py`, `src/aletheia_forensis/advisory/tests/test_inertness.py`
- Redactions: 0

```python
from __future__ import annotations

import copy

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
    state_before = copy.deepcopy(state)

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    assert result is not None
    # Defense-in-depth: MUST NOT mutate nested determinism_envelope
    assert state == state_before

```

## Payload 55

- Message: `e447f8c4-6389-4edd-a73a-c9a002da7d0c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_non_consumption.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Non-consumption guard: authoritative subsystems MUST NOT import advisory.

This is a structural enforcement test: it scans the source tree and fails if any
non-advisory module imports:

- aletheia_forensis.advisory
- from aletheia_forensis import advisory

Rationale:
Advisory is explicitly non-authoritative and out-of-band. If an authoritative
subsystem starts importing advisory artifacts directly, it risks authority leakage.
"""

from __future__ import annotations

import re
from pathlib import Path


# Import patterns that constitute "consumption" of advisory by non-advisory code.
_RE_FORBIDDEN = [
    # from aletheia_forensis.advisory import X
    re.compile(r"^\s*from\s+aletheia_forensis\.advisory\b"),
    # import aletheia_forensis.advisory (or .something)
    re.compile(r"^\s*import\s+aletheia_forensis\.advisory\b"),
    # from aletheia_forensis import advisory
    re.compile(r"^\s*from\s+aletheia_forensis\s+import\s+advisory\b"),
]


def _repo_src_root() -> Path:
    """
    Resolve src/aletheia_forensis root based on this test file location.

    This file lives at:
      src/aletheia_forensis/advisory/tests/test_non_consumption.py
    """
    return Path(__file__).resolve().parents[3]


def _iter_python_files(root: Path):
    for p in root.rglob("*.py"):
        # ignore caches / compiled artifacts
        if "__pycache__" in p.parts:
            continue
        yield p


def test_advisory_packet_is_not_authoritative_input():
    """
    No code outside src/aletheia_forensis/advisory may import advisory.

    This includes other subsystems' tests under src/aletheia_forensis/*/tests:
    those tests should validate authoritative behavior without consuming advisory.
    """
    src_root = _repo_src_root()
    advisory_root = src_root / "advisory"

    violations: list[str] = []

    for path in _iter_python_files(src_root):
        # Advisory package may import itself freely.
        if advisory_root in path.parents or path == advisory_root:
            continue

        text = path.read_text(encoding="utf-8", errors="strict")
        for i, line in enumerate(text.splitlines(), start=1):
            # Only match on import statements (avoid comments/strings as much as possible)
            if not line.lstrip().startswith(("from ", "import ")):
                continue
            if any(r.search(line) for r in _RE_FORBIDDEN):
                rel = path.relative_to(src_root)
                violations.append(f"{rel}:{i}: {line.strip()}")

    assert not violations, (
        "Advisory must remain non-authoritative and out-of-band. "
        "Found forbidden imports of aletheia_forensis.advisory outside the advisory package:\n"
        + "\n".join(violations)
    )

```

## Payload 56

- Message: `e447f8c4-6389-4edd-a73a-c9a002da7d0c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 57

- Message: `ecd82e05-8ccd-4f93-9efe-23361dbbe5ab` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
  src/aletheia_forensis/advisory/tests/
  
```

## Payload 58

- Message: `f385b0cf-f715-4f3d-a7da-cb8aaf15ad04` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
  PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q
  
```

## Payload 59

- Message: `f385b0cf-f715-4f3d-a7da-cb8aaf15ad04` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`
- Redactions: 0

```text
  src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py
  
```

## Payload 60

- Message: `f88b1b04-da75-4de9-b688-295863778be8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json`, `aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json`, `src/aletheia_forensis/advisory/load.py`, `src/aletheia_forensis/advisory/tests/test_schema_load.py`
- Redactions: 0

```python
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

```

## Payload 61

- Message: `f88b1b04-da75-4de9-b688-295863778be8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_schema_load.py`
- Redactions: 0

```python
from __future__ import annotations

from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.load import (
    load_advisory_packet_schema_v1,
    load_retrieval_set_schema_v1,
)


def test_advisory_packet_schema_loads_and_is_draft_2020_12():
    schema = load_advisory_packet_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json"

    # Redundant assertion: load() already enforces this, but keep it explicit.
    Draft202012Validator.check_schema(schema)


def test_retrieval_set_schema_loads_and_is_draft_2020_12():
    schema = load_retrieval_set_schema_v1()
    assert isinstance(schema, dict)
    assert schema.get("$schema") == "https://json-schema.org/draft/2020-12/schema"
    assert schema.get("$id") == "https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json"

    Draft202012Validator.check_schema(schema)


def test_schemas_are_distinct_objects():
    a = load_advisory_packet_schema_v1()
    r = load_retrieval_set_schema_v1()
    assert a is not r
    assert a.get("$id") != r.get("$id")

```

## Payload 62

- Message: `f88b1b04-da75-4de9-b688-295863778be8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest src/aletheia_forensis/advisory/tests -q

```