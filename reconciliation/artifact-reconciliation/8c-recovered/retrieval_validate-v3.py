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
