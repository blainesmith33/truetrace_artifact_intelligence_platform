from aletheia_forensis.dupe_mislabel.validate import (
    SchemaValidationError,
    SchemaVersionError,
    validate_artifact,
)


def _fake_id(ch: str) -> str:
    """
    Deterministically map any character to a valid hex nibble (0-9a-f)
    and produce a schema-valid blake3 ID.
    """
    hexch = format(ord(ch) % 16, "x")  # guarantees 0-9a-f
    return "blake3:" + (hexch * 64)


def test_validate_artifact_rejects_missing_schema_version():
    try:
        validate_artifact({"x": 1})
        raise AssertionError("expected SchemaValidationError")
    except SchemaValidationError:
        pass


def test_validate_artifact_rejects_unknown_schema_version():
    try:
        validate_artifact({"schema_version": "NopeSchema:999"})
        raise AssertionError("expected SchemaVersionError")
    except SchemaVersionError:
        pass


def test_validate_artifact_accepts_minimal_duplicate_object_shape():
    # Minimal schema-valid DuplicateObject
    obj = {
        "schema_version": "DuplicateObjectSchema:1",
        "duplicate_object_id": _fake_id("a"),
        "policy_snapshot_id": _fake_id("p"),
        "evidence_snapshot_id": _fake_id("e"),
        "toolchain_manifest_id": _fake_id("t"),
        "evaluation_timestamp_utc": "2026-01-31T00:00:00Z",
        "files": {
            "file_a_id": _fake_id("1"),
            "file_b_id": _fake_id("2"),
        },
        "tier": "TIER_1_BYTE_IDENTICAL",
        "state": "UNKNOWN",
        "requirements": {
            "satisfied": [],
            "missing": [],
            "failed": [],
        },
        "evidence_ids": [],
        "identity_scope": {
            "identity_scope_key": None,
            "identity_scope_status": "SCOPE_VALID",
        },
        "blockers": [],
        "confidence": "NONE",
        "stop_state": "UNKNOWN",
    }

    validate_artifact(obj)  # MUST NOT raise
