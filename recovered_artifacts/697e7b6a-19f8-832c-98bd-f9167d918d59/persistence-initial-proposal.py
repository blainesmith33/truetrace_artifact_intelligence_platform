# src/aletheia_forensis/quality/persist.py

from pathlib import Path
import json
import os
import tempfile

from aletheia_forensis.quality.object import QualityObject
from aletheia_forensis.quality.schema import validate_quality_object
from aletheia_forensis.exceptions import (
    SchemaViolationError,
    DeterminismViolationError,
    StructuralConflictError,
)


def persist_quality_object(
    *,
    root_evidence_dir: Path,
    quality_object: QualityObject,
) -> Path:
    """
    Persist a QualityObject as a write-once, deterministic artifact.

    Idempotent if identical.
    Structural halt if collision with differing bytes.
    """

    # 1. Schema validation (authoritative)
    try:
        validate_quality_object(quality_object)
    except Exception as e:
        raise SchemaViolationError(str(e)) from e

    # 2. Deterministic ID verification
    recomputed_id = QualityObject.compute_id(quality_object)
    if recomputed_id != quality_object.quality_object_id:
        raise DeterminismViolationError(
            "QualityObject ID mismatch during persistence"
        )

    # 3. Resolve target path
    objects_dir = root_evidence_dir / "objects" / "blake3"
    objects_dir.mkdir(parents=True, exist_ok=True)

    target_path = objects_dir / f"{quality_object.quality_object_id}.json"

    # 4. Canonical serialization
    payload = quality_object.to_canonical_json()
    payload_bytes = payload.encode("utf-8")

    # 5. Idempotency / collision handling
    if target_path.exists():
        existing_bytes = target_path.read_bytes()
        if existing_bytes == payload_bytes:
            return target_path
        raise StructuralConflictError(
            f"QualityObject collision with differing content: {target_path}"
        )

    # 6. Atomic write
    with tempfile.NamedTemporaryFile(
        dir=objects_dir,
        delete=False,
        mode="wb",
    ) as tf:
        tf.write(payload_bytes)
        tf.flush()
        os.fsync(tf.fileno())
        temp_path = Path(tf.name)

    temp_path.replace(target_path)

    return target_path
