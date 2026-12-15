# Raw JSON Fenced Payload Recovery — 3b

Source: `TrueTrace/3b. Quality Assessment Engine (PQ _ EC)_697e4cb2-3f2c-8330-9519-ee6a2261ea5a.raw.json`; conversation ID: `697e4cb2-3f2c-8330-9519-ee6a2261ea5a`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 109
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `0a2a6f35-1992-46c4-abde-3a353c5dd2f9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/ec.py`, `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Subsystem 3 (LOCKED): EC is penalty-based and driven entirely by PolicySnapshot.

    Implementation will:
    - start from 1.0
    - apply penalties for missing/ambiguous/unreadable/conflicting evidence
    - use NO hardcoded penalty values
    """
    raise NotImplementedError("compute_ec not implemented yet")

```

## Payload 2

- Message: `0a2a6f35-1992-46c4-abde-3a353c5dd2f9` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.ec import compute_ec, ECResult; print('EC_SKELETON_OK')"

```

## Payload 3

- Message: `0ed1ade2-8e82-4791-9fe7-d30720594193` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/quality/quality_object_schema_v1.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "QualityObjectSchema:1",
  "title": "QualityObjectSchema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "quality_object_id",
    "evidence_ids",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "pq",
    "ec",
    "comparison_outcome",
    "safety_disposition",
    "determinism_envelope"
  ],
  "properties": {
    "schema_version": {
      "type": "string",
      "const": "QualityObjectSchema:1"
    },
    "quality_object_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "evidence_ids": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "pattern": "^blake3:[0-9a-f]{64}$"
      }
    },
    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[0-9a-f]{64}$"
    },
    "pq": {
      "type": "string",
      "enum": ["HIGH", "MEDIUM", "LOW", "UNKNOWN"]
    },
    "ec": {
      "type": "number",
      "minimum": 0.0,
      "maximum": 1.0
    },
    "comparison_outcome": {
      "anyOf": [
        { "type": "null" },
        {
          "type": "string",
          "enum": ["WINNER", "LOSER", "INDISTINGUISHABLE", "UNKNOWN"]
        }
      ]
    },
    "safety_disposition": {
      "type": "string",
      "enum": ["SAFE_FOR_ACTION", "REQUIRES_ESCALATION"]
    },
    "determinism_envelope": {
      "type": "object"
    }
  }
}

```

## Payload 4

- Message: `0ed1ade2-8e82-4791-9fe7-d30720594193` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/validate.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from importlib.resources import files
from typing import Any, Dict

import jsonschema


def validate_quality_object_strict(obj: Dict[str, Any]) -> None:
    """
    Strict JSON Schema validation for QualityObjectSchema:1.

    Hard-fails (raises jsonschema.ValidationError) on any mismatch.
    """
    schema_path = files("aletheia_forensis.quality").joinpath("quality_object_schema_v1.json")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    jsonschema.validate(instance=obj, schema=schema)

```

## Payload 5

- Message: `0ed1ade2-8e82-4791-9fe7-d30720594193` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `quality_object_schema_v1.json`, `pyproject.toml`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.validate import validate_quality_object_strict; print('QUALITY_SCHEMA_VALIDATE_OK')"

```

## Payload 6

- Message: `11f2ae8d-f090-479f-9660-ace6d8f2f852` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ec.py`, `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # missing_primary_video_stream
    vps = visual.get("primary_stream", {})
    if not (isinstance(vps, dict) and vps.get("present", False)):
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # missing_video_decode_error_probe
    vdec = visual.get("decode_errors", {})
    if isinstance(vdec, dict) and not vdec.get("present", False):
        apply("missing_video_decode_error_probe", {"reason": vdec.get("reason")})

    # missing_video_corruption_probe
    vcorr = visual.get("corruption", {})
    if isinstance(vcorr, dict) and not vcorr.get("present", False):
        apply("missing_video_corruption_probe", {"reason": vcorr.get("reason")})

    # missing_primary_audio_stream
    aps = audio.get("primary_stream", {})
    if not (isinstance(aps, dict) and aps.get("present", False)):
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    # missing_audio_decode_error_probe  (THIS IS THE FIX)
    adec = audio.get("decode_errors", {})
    if isinstance(adec, dict) and not adec.get("present", False):
        apply("missing_audio_decode_error_probe", {"reason": adec.get("reason")})

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 7

- Message: `11f2ae8d-f090-479f-9660-ace6d8f2f852` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 8

- Message: `1334270d-2a9d-446e-b57d-6da2449f4aee` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/compare_build.py`
- Redactions: 0

```python
from __future__ import annotations

from .compare import ComparableQuality, compare_quality
from .enums import ComparisonOutcome, SafetyDisposition
from .object import QualityObject


def compare_quality_objects(*, left: QualityObject, right: QualityObject) -> QualityObject:
    """
    Pairwise comparison (locked).

    Returns a NEW QualityObject for 'left' with:
      - comparison_outcome set relative to 'right'
      - determinism_envelope bound to the right-side QualityObject ID
      - safety_disposition escalated if outcome UNKNOWN

    Does not mutate inputs.
    """
    outcome = compare_quality(
        left=ComparableQuality(pq=left.pq, ec=left.ec),
        right=ComparableQuality(pq=right.pq, ec=right.ec),
    )

    if outcome == ComparisonOutcome.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = left.safety_disposition

    # Determinism binding: include comparator identity
    det = dict(left.determinism_envelope)
    det["compared_against_quality_object_id"] = right.quality_object_id

    return QualityObject(
        schema_version=left.schema_version,
        evidence_ids=left.evidence_ids,
        evidence_snapshot_id=left.evidence_snapshot_id,
        policy_snapshot_id=left.policy_snapshot_id,
        pq=left.pq,
        ec=left.ec,
        comparison_outcome=outcome,
        safety_disposition=safety,
        determinism_envelope=det,
    )

```

## Payload 9

- Message: `1334270d-2a9d-446e-b57d-6da2449f4aee` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_build_min.py

```

## Payload 10

- Message: `2515da99-f114-403f-bbfc-99976f71bd46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Stepwise EC implementation:
    - Start ec at 1.0
    - Apply penalties (policy-driven) for:
        - missing_primary_video_stream
        - missing_video_decode_error_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # 1) Missing primary video stream
    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))
    if missing_primary_video:
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # 2) Missing video decode error probe
    vdec = visual.get("decode_errors", {})
    missing_video_decode_probe = isinstance(vdec, dict) and not vdec.get("present", False)
    if missing_video_decode_probe:
        apply(
            "missing_video_decode_error_probe",
            {"reason": vdec.get("reason")},
        )

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 11

- Message: `2515da99-f114-403f-bbfc-99976f71bd46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
    # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
    ev = _FakeEvidence(has_video=True)
    policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_decode_error_probe"

```

## Payload 12

- Message: `2515da99-f114-403f-bbfc-99976f71bd46` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 13

- Message: `26d1690f-9074-4e88-9cde-67fb045c50bd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Stepwise EC implementation:
    - Start ec at 1.0
    - Apply penalties (policy-driven) for:
        - missing_primary_video_stream
        - missing_video_decode_error_probe
        - missing_video_corruption_probe
        - missing_primary_audio_stream
        - missing_audio_decode_error_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # 1) Missing primary video stream
    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))
    if missing_primary_video:
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # 2) Missing video decode error probe
    vdec = visual.get("decode_errors", {})
    missing_video_decode_probe = isinstance(vdec, dict) and not vdec.get("present", False)
    if missing_video_decode_probe:
        apply(
            "missing_video_decode_error_probe",
            {"reason": vdec.get("reason")},
        )

    # 3) Missing video corruption probe
    vcorr = visual.get("corruption", {})
    missing_video_corruption_probe = isinstance(vcorr, dict) and not vcorr.get("present", False)
    if missing_video_corruption_probe:
        apply(
            "missing_video_corruption_probe",
            {"reason": vcorr.get("reason")},
        )

    # 4) Missing primary audio stream
    aps = audio.get("primary_stream", {})
    missing_primary_audio = not (isinstance(aps, dict) and aps.get("present", False))
    if missing_primary_audio:
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    # 5) Missing audio decode error probe
    adec = audio.get("decode_errors", {})
    missing_audio_decode_probe = isinstance(adec, dict) and not adec.get("present", False)
    if missing_audio_decode_probe:
        apply(
            "missing_audio_decode_error_probe",
            {"reason": adec.get("reason")},
        )

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 14

- Message: `26d1690f-9074-4e88-9cde-67fb045c50bd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
    ev = _FakeEvidence(has_video=True)  # audio is None, so decode probe is missing
    policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.85
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_audio_decode_error_probe"

```

## Payload 15

- Message: `26d1690f-9074-4e88-9cde-67fb045c50bd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 16

- Message: `34393ffd-f552-42f0-82e7-ecc0d854a059` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/object.py`
- Redactions: 0

```python
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

```

## Payload 17

- Message: `34393ffd-f552-42f0-82e7-ecc0d854a059` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/object.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.constants import HASH_PREFIX
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    # ──────────────────────────────────────────────────────────────
    # Deterministic identity
    # ──────────────────────────────────────────────────────────────

    def _canonical_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_ids": self.evidence_ids,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX}{digest}"

    # ──────────────────────────────────────────────────────────────
    # Serialization
    # ──────────────────────────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

```

## Payload 18

- Message: `3f18177a-563a-451f-b1ff-a3ea1219a098` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_pq_monotonicity.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel
from aletheia_forensis.quality.errors import PQMonotonicityViolation


class _FakeVideo:
    def __init__(self):
        # Force LOW by making resolution very small but still "minimum evidence met"
        self.codec = "h264"
        self.width = 640
        self.height = 360
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = None


def test_pq_monotonicity_violation_hard_stops_on_downgrade_attempt():
    ev = _FakeEvidence()
    policy = {}  # policy is unused by derive_pq (signature consistency only)

    with pytest.raises(PQMonotonicityViolation):
        derive_pq(
            evidence_object=ev,
            policy_snapshot=policy,
            prior_pq=PQLevel.HIGH,
        )

```

## Payload 19

- Message: `3f18177a-563a-451f-b1ff-a3ea1219a098` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_monotonicity.py

```

## Payload 20

- Message: `3f3d7efd-d250-45a3-930f-423565fe59db` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/errors.py`
- Redactions: 0

```python
from __future__ import annotations


class QualityHardStop(Exception):
    """
    Base class for hard-stop failures in Subsystem 3.

    Each hard-stop MUST map to an authoritative stop-state.
    """
    stop_state: str = "HALT_STRUCTURAL"
    code: str = "QUALITY_HARD_STOP"


class SchemaVersionError(QualityHardStop):
    code = "SCHEMA_VERSION_UNSUPPORTED"


class PQMonotonicityViolation(QualityHardStop):
    code = "PQ_MONOTONICITY_VIOLATION"

    def __init__(self, prior: str, attempted: str):
        super().__init__(f"PQ monotonicity violation: prior={prior} attempted={attempted}")
        self.prior = prior
        self.attempted = attempted


class PolicyPenaltyConfigError(QualityHardStop):
    """
    Raised when EC penalties cannot be retrieved from the PolicySnapshot.
    EC must be policy-driven; no hardcoded defaults are permitted.
    """
    code = "EC_POLICY_PENALTY_CONFIG_MISSING"

    def __init__(self, detail: str):
        super().__init__(detail)
        self.detail = detail

```

## Payload 21

- Message: `3f3d7efd-d250-45a3-930f-423565fe59db` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]  # explanatory only; policy-driven


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties_from_policy(policy_snapshot: Any) -> Dict[str, float]:
    """
    Policy-driven penalty table retrieval.

    This function is intentionally strict:
    - If policy doesn't expose penalties, we hard-stop.
    - No defaults are permitted (locked governance).
    """
    # Preferred: policy_snapshot.ec_penalties (dict[str, float])
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    # Alternative: policy_snapshot.get("ec_penalties") if it's dict-like
    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose EC penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(
    *,
    evidence_object: Any,
    policy_snapshot: Any,
) -> ECResult:
    """
    Evidence Completeness (EC):
    - Starts at 1.0
    - Applies ONLY policy-defined penalties for missing/ambiguous/unreadable evidence
    - Penalizes: missing probes, missing primary streams, missing defect probes, ambiguity markers
    """
    penalties = _get_ec_penalties_from_policy(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    applied: list[Dict[str, Any]] = []
    ec = 1.0

    def apply(code: str, meta: Dict[str, Any] | None = None) -> None:
        nonlocal ec
        if code not in penalties:
            # If policy omits a code, we treat it as "no penalty" (policy choice).
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        item = {"code": code, "penalty": p}
        if meta:
            item["meta"] = meta
        applied.append(item)

    # Visual primary stream missing
    vps = visual.get("primary_stream", {})
    if not isinstance(vps, dict) or not vps.get("present", False):
        apply("missing_primary_video_stream", {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"})

    # Visual defect probes missing
    vdec = visual.get("decode_errors", {})
    if isinstance(vdec, dict) and not vdec.get("present", False):
        apply("missing_video_decode_error_probe", {"reason": vdec.get("reason")})

    vcorr = visual.get("corruption", {})
    if isinstance(vcorr, dict) and not vcorr.get("present", False):
        apply("missing_video_corruption_probe", {"reason": vcorr.get("reason")})

    # Audio primary stream missing (secondary, but still completeness)
    aps = audio.get("primary_stream", {})
    if not isinstance(aps, dict) or not aps.get("present", False):
        apply("missing_primary_audio_stream", {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"})

    # Audio defect probes missing
    adec = audio.get("decode_errors", {})
    if isinstance(adec, dict) and not adec.get("present", False):
        apply("missing_audio_decode_error_probe", {"reason": adec.get("reason")})

    adrop = audio.get("dropouts", {})
    if isinstance(adrop, dict) and not adrop.get("present", False):
        apply("missing_audio_dropout_probe", {"reason": adrop.get("reason")})

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 22

- Message: `3f3d7efd-d250-45a3-930f-423565fe59db` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/compare.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .enums import PQLevel, ComparisonOutcome
from .pq import _pq_rank  # internal rank helper is deterministic


@dataclass(frozen=True)
class ComparableQuality:
    pq: PQLevel
    ec: float


def compare_quality(
    *,
    left: ComparableQuality,
    right: ComparableQuality,
) -> ComparisonOutcome:
    """
    Locked comparison rules:
    1) If PQ decisively different → higher PQ wins/loses
    2) If PQ equal or not comparable → higher EC wins
    3) If PQ and EC both equal → INDISTINGUISHABLE
    4) If evidence insufficient → UNKNOWN
    """
    # Evidence insufficient (locked): PQ UNKNOWN means not comparable
    if left.pq == PQLevel.UNKNOWN or right.pq == PQLevel.UNKNOWN:
        return ComparisonOutcome.UNKNOWN

    # 1) PQ decisively different
    lr = _pq_rank(left.pq)
    rr = _pq_rank(right.pq)
    if lr != rr:
        return ComparisonOutcome.WINNER if lr > rr else ComparisonOutcome.LOSER

    # 2) PQ equal → EC
    if left.ec > right.ec:
        return ComparisonOutcome.WINNER
    if left.ec < right.ec:
        return ComparisonOutcome.LOSER

    # 3) both equal
    return ComparisonOutcome.INDISTINGUISHABLE

```

## Payload 23

- Message: `43dd31fa-fca3-4a68-8cef-8486dc2b6dc1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/pq.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

from .enums import PQLevel
from .errors import PQMonotonicityViolation
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class PQResult:
    pq: PQLevel
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _pq_rank(pq: PQLevel) -> int:
    # Higher is better
    return {
        PQLevel.UNKNOWN: 0,
        PQLevel.LOW: 1,
        PQLevel.MEDIUM: 2,
        PQLevel.HIGH: 3,
    }[pq]


def _has_minimum_visual_evidence(v: Dict[str, Any]) -> bool:
    """
    Minimum evidence required per locked spec:
    - primary video stream must be present
    - resolution must be known (width/height)
    - bit depth / transfer info is desirable but not required unless policy says so
      (policy-gating not implemented here; this is purely structural minimum)
    """
    ps = v.get("primary_stream")
    if not isinstance(ps, dict) or not ps.get("present", False):
        return False

    # Require basic resolution
    width = ps.get("width")
    height = ps.get("height")
    if width is None or height is None:
        return False

    return True


def _derive_visual_pq(v: Dict[str, Any]) -> PQLevel:
    """
    Visual dominates.
    Ordinal classification using only authoritative stream facts.
    This implementation is intentionally conservative:
    - UNKNOWN if minimum evidence not met
    - LOW/MEDIUM/HIGH based on resolution + major fidelity indicators when present
    """
    if not _has_minimum_visual_evidence(v):
        return PQLevel.UNKNOWN

    ps = v["primary_stream"]
    width = int(ps["width"])
    height = int(ps["height"])

    # Structural/integrity defects: if corruption detected True, force LOW.
    corr = v.get("corruption")
    if isinstance(corr, dict) and corr.get("present", False) and corr.get("detected", False):
        return PQLevel.LOW

    dec = v.get("decode_errors")
    if isinstance(dec, dict) and dec.get("present", False):
        # If decode errors are present and nonzero, treat as LOW (observable defect).
        try:
            if int(dec.get("count", 0)) > 0:
                return PQLevel.LOW
        except Exception:
            # If count is unreadable, do not guess; fall through.
            pass

    # Resolution buckets (authoritative, objective)
    # Note: These are not "source labels"—just pixel dimensions.
    pixels = width * height

    # Conservative thresholds:
    # - >= ~8.0MP (e.g., 3840x2160) => candidate HIGH
    # - >= ~2.0MP (e.g., 1920x1080) => candidate MEDIUM
    # - otherwise LOW
    if pixels >= 7_900_000:
        base = PQLevel.HIGH
    elif pixels >= 2_000_000:
        base = PQLevel.MEDIUM
    else:
        base = PQLevel.LOW

    # If we can authoritatively see high fidelity characteristics, we keep base.
    # If we can authoritatively see *reduced* fidelity characteristics, we may cap.
    bit_depth = ps.get("bit_depth")
    if bit_depth is not None:
        try:
            bd = int(bit_depth)
            # Very low bit depth is a strong objective downgrade signal.
            if bd <= 8 and base == PQLevel.HIGH:
                base = PQLevel.MEDIUM
        except Exception:
            pass

    return base


def derive_pq(
    *,
    evidence_object: Any,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
) -> PQResult:
    """
    Derive Playback Quality (PQ) from authoritative evidence only.

    - Visual dominates audio.
    - If minimum evidence insufficient => PQ.UNKNOWN.
    - Enforce monotonicity: any downgrade attempt => HARD_STOP.
    """
    # NOTE: policy_snapshot is accepted for signature consistency,
    # but PQ derivation here is not policy-tunable (locked).
    _ = policy_snapshot

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)  # extracted but not used to override visual

    visual_pq = _derive_visual_pq(visual)

    # Audio is secondary; it can only provide *supporting reasons*,
    # never raise PQ above visual-determined bucket.
    pq = visual_pq

    reasons: list[str] = []
    if pq == PQLevel.UNKNOWN:
        reasons.append("minimum_visual_evidence_not_met")
    else:
        reasons.append(f"visual_bucket:{pq.value}")

    # Monotonicity enforcement
    if prior_pq is not None and _pq_rank(pq) < _pq_rank(prior_pq):
        raise PQMonotonicityViolation(prior=prior_pq.value, attempted=pq.value)

    return PQResult(pq=pq, reasons=tuple(reasons))

```

## Payload 24

- Message: `44a6eaab-1b07-4ef6-b2c1-ed5f29c54d46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `constants.py`, `src/aletheia_forensis/core/hashing.py`
- Redactions: 0

```python
from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Returns lowercase hex digest of blake3(data).
    Deterministic and stable.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()

```

## Payload 25

- Message: `44a6eaab-1b07-4ef6-b2c1-ed5f29c54d46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/hashing.py`, `src/aletheia_forensis/core/serialization.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from typing import Any


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON serialization:
    - UTF-8
    - sorted keys
    - no insignificant whitespace
    This is the input to deterministic IDs.
    """
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")

```

## Payload 26

- Message: `44a6eaab-1b07-4ef6-b2c1-ed5f29c54d46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/serialization.py`, `src/aletheia_forensis/core/constants.py`
- Redactions: 0

```python
HASH_PREFIX = "blake3:"

```

## Payload 27

- Message: `44a6eaab-1b07-4ef6-b2c1-ed5f29c54d46` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/constants.py`, `quality/object.py`
- Redactions: 0

```python
from aletheia_forensis.core.constants import HASH_PREFIX
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

```

## Payload 28

- Message: `4daf97e6-9799-4f33-bfac-baa8d8fea974` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/quality

```

## Payload 29

- Message: `4daf97e6-9799-4f33-bfac-baa8d8fea974` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/__init__.py`
- Redactions: 0

```python
"""
Subsystem 3 — Quality Assessment (PQ / EC)

IMPLEMENTATION ONLY.
All behavior is governed by the locked Subsystem 3 design/spec chat.
"""

```

## Payload 30

- Message: `4daf97e6-9799-4f33-bfac-baa8d8fea974` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/__init__.py`, `src/aletheia_forensis/quality/enums.py`
- Redactions: 0

```python
from enum import Enum


class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"

```

## Payload 31

- Message: `4daf97e6-9799-4f33-bfac-baa8d8fea974` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/enums.py`, `src/aletheia_forensis/quality/schema.py`
- Redactions: 0

```python
QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"

```

## Payload 32

- Message: `4daf97e6-9799-4f33-bfac-baa8d8fea974` (assistant, channel final)
- Language: `python`
- Nearby path hints: `is/quality/enums.py`, `src/aletheia_forensis/quality/schema.py`, `src/aletheia_forensis/quality/errors.py`
- Redactions: 0

```python
class QualityHardStop(Exception):
    """
    Base class for hard-stop failures in Subsystem 3.

    Each hard-stop MUST map to an authoritative stop-state.
    """
    stop_state: str = "HALT_STRUCTURAL"
    code: str = "QUALITY_HARD_STOP"


class SchemaVersionError(QualityHardStop):
    code = "SCHEMA_VERSION_UNSUPPORTED"


class PQMonotonicityViolation(QualityHardStop):
    code = "PQ_MONOTONICITY_VIOLATION"

    def __init__(self, prior: str, attempted: str):
        super().__init__(f"PQ monotonicity violation: prior={prior} attempted={attempted}")
        self.prior = prior
        self.attempted = attempted

```

## Payload 33

- Message: `530e1551-319a-40d4-872a-56d2549c0af6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/errors.py`, `src/aletheia_forensis/quality/errors.py`
- Redactions: 0

```python
class PolicyPenaltyConfigError(QualityHardStop):
    """
    EC must be policy-driven. If EC penalty definitions cannot be obtained
    from PolicySnapshot, we must hard-stop (structural).
    """
    code = "EC_POLICY_PENALTY_CONFIG_MISSING"

    def __init__(self, detail: str):
        super().__init__(detail)
        self.detail = detail

```

## Payload 34

- Message: `530e1551-319a-40d4-872a-56d2549c0af6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `quality/errors.py`, `src/aletheia_forensis/quality/errors.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.errors import PolicyPenaltyConfigError; print('EC_ERROR_OK')"

```

## Payload 35

- Message: `5a254efb-2382-4445-b3a1-d5612e07cd95` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.pq import derive_pq
from aletheia_forensis.quality.enums import PQLevel


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = None  # minimum visual evidence not met
        self.primary_audio_stream = None


def test_pq_unknown_when_minimum_visual_evidence_missing():
    ev = _FakeEvidence()
    policy = {}

    r = derive_pq(evidence_object=ev, policy_snapshot=policy, prior_pq=None)

    assert r.pq == PQLevel.UNKNOWN

```

## Payload 36

- Message: `5a254efb-2382-4445-b3a1-d5612e07cd95` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `est_quality_pq_unknown_minimum_evidence.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py

```

## Payload 37

- Message: `631a0488-5d2b-4c45-b64a-fefc61251bf0` (assistant, channel final)
- Language: `python`
- Nearby path hints: `dev_smoke.py`, `src/aletheia_forensis/dev_smoke_quality.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _FakePolicy:
    def __init__(self):
        self.ec_penalties = {
            # safe defaults for smoke: include keys but zero them
            "missing_primary_video_stream": 0.0,
            "missing_video_decode_error_probe": 0.0,
            "missing_video_corruption_probe": 0.0,
            "missing_primary_audio_stream": 0.0,
            "missing_audio_decode_error_probe": 0.0,
            "missing_audio_dropout_probe": 0.0,
        }


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def main() -> None:
    ev = _FakeEvidence()
    policy = _FakePolicy()

    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "extractor_binary_hash": _fake_id("b"),
        "extractor_config_hash": _fake_id("c"),
    }

    qo = build_quality_object(
        evidence_object=ev,
        evidence_object_id=_fake_id("a"),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    print("SMOKE_OK")
    print("quality_object_id:", qo.quality_object_id)
    print("pq:", qo.pq.value)
    print("ec:", qo.ec)
    print("safety_disposition:", qo.safety_disposition.value)


if __name__ == "__main__":
    main()

```

## Payload 38

- Message: `631a0488-5d2b-4c45-b64a-fefc61251bf0` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_smoke_quality

```

## Payload 39

- Message: `6b50553f-c55c-44e7-8428-9363c46c05b1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `errors.py`, `src/aletheia_forensis/quality/errors.py`
- Redactions: 0

```python
class QualityHardStop(Exception):
    """
    Base class for hard-stop failures in Subsystem 3.

    Each hard-stop MUST map to an authoritative stop-state.
    """
    stop_state: str = "HALT_STRUCTURAL"
    code: str = "QUALITY_HARD_STOP"


class SchemaVersionError(QualityHardStop):
    code = "SCHEMA_VERSION_UNSUPPORTED"


class PQMonotonicityViolation(QualityHardStop):
    code = "PQ_MONOTONICITY_VIOLATION"

    def __init__(self, prior: str, attempted: str):
        super().__init__(f"PQ monotonicity violation: prior={prior} attempted={attempted}")
        self.prior = prior
        self.attempted = attempted

```

## Payload 40

- Message: `6b50553f-c55c-44e7-8428-9363c46c05b1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.errors import PQMonotonicityViolation; print('ERRORS_OK')"

```

## Payload 41

- Message: `6cab3eee-f3bf-49d6-978e-e1f31f92bc90` (assistant, channel final)
- Language: `python`
- Nearby path hints: `compare.py`, `pq.py`, `src/aletheia_forensis/quality/compare.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass

from .enums import PQLevel, ComparisonOutcome
from .pq import _pq_rank


@dataclass(frozen=True)
class ComparableQuality:
    pq: PQLevel
    ec: float


def compare_quality(*, left: ComparableQuality, right: ComparableQuality) -> ComparisonOutcome:
    """
    Locked comparison rules.

    Allowed outcomes:
      - WINNER
      - LOSER
      - INDISTINGUISHABLE
      - UNKNOWN
    """
    # evidence insufficient
    if left.pq == PQLevel.UNKNOWN or right.pq == PQLevel.UNKNOWN:
        return ComparisonOutcome.UNKNOWN

    # PQ decides
    lr = _pq_rank(left.pq)
    rr = _pq_rank(right.pq)
    if lr != rr:
        return ComparisonOutcome.WINNER if lr > rr else ComparisonOutcome.LOSER

    # EC decides
    if left.ec > right.ec:
        return ComparisonOutcome.WINNER
    if left.ec < right.ec:
        return ComparisonOutcome.LOSER

    return ComparisonOutcome.INDISTINGUISHABLE

```

## Payload 42

- Message: `6cab3eee-f3bf-49d6-978e-e1f31f92bc90` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_min.py

```

## Payload 43

- Message: `6d853dc8-7281-4b47-ac15-1384c616fd5f` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_object_schema_v1.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.validate import validate_quality_object_strict
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _FakePolicy:
    def __init__(self):
        self.ec_penalties = {
            "missing_primary_video_stream": 0.0,
            "missing_video_decode_error_probe": 0.0,
            "missing_video_corruption_probe": 0.0,
            "missing_primary_audio_stream": 0.0,
            "missing_audio_decode_error_probe": 0.0,
            "missing_audio_dropout_probe": 0.0,
        }


def _fake_id(hex_ch: str) -> str:
    """
    Produce a syntactically valid blake3 id for schema tests:
    - must match ^blake3:[0-9a-f]{64}$
    """
    if hex_ch not in "0123456789abcdef":
        raise ValueError("hex_ch must be a single lowercase hex character")
    return "blake3:" + (hex_ch * 64)[:64]


def test_quality_object_schema_v1_validation_passes():
    ev = _FakeEvidence()
    policy = _FakePolicy()

    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("a"),
        "extractor_binary_hash": _fake_id("b"),
        "extractor_config_hash": _fake_id("c"),
    }

    qo = build_quality_object(
        evidence_object=ev,
        evidence_object_id=_fake_id("d"),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    validate_quality_object_strict(qo.to_dict())

```

## Payload 44

- Message: `6d853dc8-7281-4b47-ac15-1384c616fd5f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_object_schema_v1.py

```

## Payload 45

- Message: `74779a79-a01a-432a-81de-82fe99f9a338` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT ROLE: IMPLEMENTATION (3b) — CLOSED / FROZEN

PHASE STATUS:
- DESIGN: COMPLETE (LOCKED)
- IMPLEMENTATION: PARTIALLY COMPLETE
- GOVERNANCE: FULLY APPLIED

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)

GOVERNANCE (ALL ENFORCED):
- Evidence Snapshot Binding
- Schema Compatibility & Version Enforcement
- Stop-State Algebra
- Authoritative vs Descriptive Data
- Advisory Non-Authority
- Determinism Envelope & Reproducibility
- No Raw Logs as Authority

────────────────────────────────────────
IMPLEMENTATION STATE (AS OF CHAT 3b CLOSE)
────────────────────────────────────────

IMPLEMENTED AND VERIFIED (TESTED):

✔ Playback Quality (PQ)
- Visual-dominant PQ derivation
- Minimum evidence gating → PQ.UNKNOWN
- Strict monotonicity enforcement
- PQMonotonicityViolation → HALT_STRUCTURAL
- Tests:
  - PQ downgrade hard-stop
  - PQ.UNKNOWN on missing visual evidence

✔ Evidence Completeness (EC)
- Penalty-based EC computation
- EC driven entirely by PolicySnapshot.ec_penalties
- Implemented penalty codes:
  - missing_primary_video_stream
  - missing_video_decode_error_probe
  - missing_video_corruption_probe
  - missing_primary_audio_stream
  - missing_audio_decode_error_probe
  - missing_audio_dropout_probe
- Tests cover each penalty independently
- No hardcoded penalty values

✔ Comparison Logic
- Locked comparison rules:
  1) PQ dominates
  2) EC breaks ties
  3) INDISTINGUISHABLE when equal
  4) UNKNOWN when insufficient evidence
- Pairwise comparison builder implemented
- Determinism envelope binds comparator QualityObject ID

✔ QualityObject
- Immutable, deterministic QualityObject implementation
- Deterministic ID via canonical JSON + blake3
- evidence_ids serialized as array (schema-compliant)
- Schema version enforced strictly

✔ JSON Schema
- QualityObjectSchema:1 defined
- Strict jsonschema validation implemented
- Schema validation test passes

✔ Builders
- build_quality_object(): single-object assessment
- compare_quality_objects(): pairwise comparison
- Safety disposition rules applied conservatively

✔ Determinism
- Determinism envelope bound into QualityObject
- Deterministic IDs verified by test
- Comparison determinism binds compared-against object ID

✔ Smoke Test
- dev_smoke_quality.py produces deterministic, valid output

────────────────────────────────────────
WHAT IS NOT YET IMPLEMENTED
────────────────────────────────────────

✖ Persistence
- No persist_quality_object() yet
- No write-once / idempotent storage to:
  evidence_store/objects/blake3

✖ Subsystem Entry Integration
- Not yet wired into a higher-level orchestrator
- No batch / snapshot-level runner

✖ Optional Hardening
- Centralized schema registry (if desired)
- Persistence-level locking / collision handling
- CLI or planner-facing entrypoint

────────────────────────────────────────
RULES GOING FORWARD
────────────────────────────────────────

- THIS CHAT (3b) IS FROZEN
- NO FURTHER IMPLEMENTATION HERE
- NO DESIGN CHANGES PERMITTED HERE

NEXT PHASE:
- New chat: “Subsystem 3c — Quality Assessment (PQ / EC) — Implementation Continuation”

ESCALATION RULE:
If a design defect or ambiguity is discovered:
- STOP implementation
- Return to Subsystem 3 Design Chat (Chat 3)
- Apply an explicit design amendment
- Resume only after re-lock

END OF TRANSFER BLOCK

```

## Payload 46

- Message: `7d7206f0-9227-4b94-86b4-b2337d75755b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Minimal EC implementation (stepwise build):
    - Start ec at 1.0
    - Apply ONE penalty: missing_primary_video_stream
    """
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))

    if missing_primary_video:
        code = "missing_primary_video_stream"
        if code in penalties:
            p = float(penalties[code])
            ec = _clamp01(ec - p)
            applied.append(
                {
                    "code": code,
                    "penalty": p,
                    "meta": {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
                }
            )

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 47

- Message: `7d7206f0-9227-4b94-86b4-b2337d75755b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.ec import compute_ec; print('EC_MIN_OK')"

```

## Payload 48

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `python`
- Nearby path hints: `core/constants.py`, `core/ids.py`, `core/hashes.py`, `core/hashing.py`, `core/serialization.py`, `quality/object.py`, `src/aletheia_forensis/core/ids.py`
- Redactions: 0

```python
# src/aletheia_forensis/core/ids.py

HASH_PREFIX_BLAKE3 = "blake3:"

```

## Payload 49

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `python`
- Nearby path hints: `core/ids.py`, `core/hashes.py`, `core/hashing.py`, `core/serialization.py`, `quality/object.py`, `src/aletheia_forensis/core/ids.py`, `src/aletheia_forensis/core/hashing.py`
- Redactions: 0

```python
# src/aletheia_forensis/core/hashing.py

from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Deterministic blake3 hex digest for bytes-like input.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()

```

## Payload 50

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/hashing.py`, `src/aletheia_forensis/core/serialization.py`
- Redactions: 0

```python
# src/aletheia_forensis/core/serialization.py

from __future__ import annotations

import json
from typing import Any


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes used for deterministic hashing.
    """
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")

```

## Payload 51

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `python`
- Nearby path hints: `on.py`, `src/aletheia_forensis/core/__init__.py`, `quality/object.py`
- Redactions: 0

```python
from aletheia_forensis.core.ids import HASH_PREFIX_BLAKE3
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

```

## Payload 52

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/__init__.py`, `quality/object.py`
- Redactions: 0

```python
return f"{HASH_PREFIX_BLAKE3}{digest}"

```

## Payload 53

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `core/constants.py`, `core/ids.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.object import QualityObject; print('IMPORT_OK')"

```

## Payload 54

- Message: `8075a23f-b12c-497c-b1f2-ff842f665533` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `core/constants.py`, `core/ids.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 55

- Message: `8b99ea37-c300-4810-91ea-c15406844615` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/object.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.ids import HASH_PREFIX_BLAKE3
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    def _canonical_dict(self) -> Dict[str, Any]:
        # IMPORTANT: use list for evidence_ids to satisfy JSON Schema ("array")
        # and to ensure stable JSON serialization.
        return {
            "schema_version": self.schema_version,
            "evidence_ids": list(self.evidence_ids),
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX_BLAKE3}{digest}"

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

```

## Payload 56

- Message: `8b99ea37-c300-4810-91ea-c15406844615` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_object_schema_v1.py

```

## Payload 57

- Message: `9361e26c-1f08-401b-915c-f6606924e8bd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Stepwise EC implementation:
    - Start ec at 1.0
    - Apply penalties (policy-driven) for:
        - missing_primary_video_stream
        - missing_video_decode_error_probe
        - missing_video_corruption_probe
    """
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # 1) Missing primary video stream
    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))
    if missing_primary_video:
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # 2) Missing video decode error probe
    vdec = visual.get("decode_errors", {})
    missing_video_decode_probe = isinstance(vdec, dict) and not vdec.get("present", False)
    if missing_video_decode_probe:
        apply(
            "missing_video_decode_error_probe",
            {"reason": vdec.get("reason")},
        )

    # 3) Missing video corruption probe
    vcorr = visual.get("corruption", {})
    missing_video_corruption_probe = isinstance(vcorr, dict) and not vcorr.get("present", False)
    if missing_video_corruption_probe:
        apply(
            "missing_video_corruption_probe",
            {"reason": vcorr.get("reason")},
        )

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 58

- Message: `9361e26c-1f08-401b-915c-f6606924e8bd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
    # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
    ev = _FakeEvidence(has_video=True)
    policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_corruption_probe"

```

## Payload 59

- Message: `9361e26c-1f08-401b-915c-f6606924e8bd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 60

- Message: `99dec590-4bab-43b3-a490-db435460fce5` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_build_min.py

```

## Payload 61

- Message: `b048eb5d-10cb-4bc7-80b9-79c03679c240` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/object.py`, `src/aletheia_forensis/quality/object.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.constants import HASH_PREFIX
from aletheia_forensis.core.hashing import blake3_hash_bytes
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    # ──────────────────────────────────────────────────────────────
    # Deterministic identity
    # ──────────────────────────────────────────────────────────────

    def _canonical_dict(self) -> Dict[str, Any]:
        """
        Canonical, hash-stable representation.
        """
        return {
            "schema_version": self.schema_version,
            "evidence_ids": self.evidence_ids,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash_bytes(canonical_bytes)
        return f"{HASH_PREFIX}{digest}"

    # ──────────────────────────────────────────────────────────────
    # Serialization
    # ──────────────────────────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

```

## Payload 62

- Message: `b2813b1a-0bb3-48b9-a71c-a95d6185d560` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_build_min.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_build_quality_object_sets_evidence_ids_and_is_deterministic():
    ev = _FakeEvidence()
    policy = _PolicyAttr({})  # no penalties applied
    determinism = {
        "schema_version": "QualityObjectSchema:1",
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "extractor_binary_hash": "blake3:" + ("b" * 64),
        "extractor_config_hash": "blake3:" + ("c" * 64),
    }

    q1 = build_quality_object(
        evidence_object=ev,
        evidence_object_id="blake3:" + ("a" * 64),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )
    q2 = build_quality_object(
        evidence_object=ev,
        evidence_object_id="blake3:" + ("a" * 64),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    assert q1.evidence_ids == (("blake3:" + ("a" * 64)),)
    assert q2.evidence_ids == (("blake3:" + ("a" * 64)),)

    # Deterministic ID for identical inputs
    assert q1.quality_object_id == q2.quality_object_id

    # With video present and resolution known, PQ should not be UNKNOWN
    assert q1.pq != PQLevel.UNKNOWN

    # Single-object builder: SAFE unless PQ UNKNOWN
    assert q1.safety_disposition == SafetyDisposition.SAFE_FOR_ACTION

```

## Payload 63

- Message: `b2813b1a-0bb3-48b9-a71c-a95d6185d560` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_build_min.py

```

## Payload 64

- Message: `b3521bd0-e1d4-4caa-aae2-7e722a15a2e6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # missing_primary_video_stream
    vps = visual.get("primary_stream", {})
    if not (isinstance(vps, dict) and vps.get("present", False)):
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # missing_video_decode_error_probe
    vdec = visual.get("decode_errors", {})
    if isinstance(vdec, dict) and not vdec.get("present", False):
        apply("missing_video_decode_error_probe", {"reason": vdec.get("reason")})

    # missing_video_corruption_probe
    vcorr = visual.get("corruption", {})
    if isinstance(vcorr, dict) and not vcorr.get("present", False):
        apply("missing_video_corruption_probe", {"reason": vcorr.get("reason")})

    # missing_primary_audio_stream
    aps = audio.get("primary_stream", {})
    if not (isinstance(aps, dict) and aps.get("present", False)):
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    # missing_audio_decode_error_probe
    adec = audio.get("decode_errors", {})
    if isinstance(adec, dict) and not adec.get("present", False):
        apply("missing_audio_decode_error_probe", {"reason": adec.get("reason")})

    # missing_audio_dropout_probe  (NEW IN STEP 10)
    adrop = audio.get("dropouts", {})
    if isinstance(adrop, dict) and not adrop.get("present", False):
        apply("missing_audio_dropout_probe", {"reason": adrop.get("reason")})

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 65

- Message: `b3521bd0-e1d4-4caa-aae2-7e722a15a2e6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
def test_ec_applies_missing_audio_dropout_probe_penalty_when_configured():
    ev = _FakeEvidence(has_video=True, has_audio=True)  # FakeAudio.dropouts_detected=None
    policy = _PolicyAttr({"missing_audio_dropout_probe": 0.12})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.88
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_audio_dropout_probe"

```

## Payload 66

- Message: `b3521bd0-e1d4-4caa-aae2-7e722a15a2e6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 67

- Message: `b6f651ba-e272-44d8-a46d-a7c7ea29e411` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/build.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Optional

from .enums import PQLevel, SafetyDisposition, ComparisonOutcome
from .object import QualityObject
from .pq import derive_pq
from .ec import compute_ec
from .schema import QUALITY_SCHEMA_VERSION


def build_quality_object(
    *,
    evidence_object: Any,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
    comparison_outcome: Optional[ComparisonOutcome] = None,
    determinism_envelope: Dict[str, Any],
) -> QualityObject:
    """
    Minimal builder for a single file's quality assessment.

    - PQ derived only from EvidenceObject
    - EC computed only from PolicySnapshot penalties + evidence presence
    - safety_disposition:
        - REQUIRES_ESCALATION if PQ is UNKNOWN
        - otherwise SAFE_FOR_ACTION (for single-object assessments)
          (comparison stage may still escalate later)
    """
    pq_res = derive_pq(evidence_object=evidence_object, policy_snapshot=policy_snapshot, prior_pq=prior_pq)
    ec_res = compute_ec(evidence_object=evidence_object, policy_snapshot=policy_snapshot)

    if pq_res.pq == PQLevel.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = SafetyDisposition.SAFE_FOR_ACTION

    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=(getattr(evidence_object, "evidence_object_id", None) or "UNKNOWN_EVIDENCE_ID",),
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        pq=pq_res.pq,
        ec=ec_res.ec,
        comparison_outcome=comparison_outcome,
        safety_disposition=safety,
        determinism_envelope=determinism_envelope,
    )

```

## Payload 68

- Message: `b6f651ba-e272-44d8-a46d-a7c7ea29e411` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.build import build_quality_object; print('QUALITY_BUILD_OK')"

```

## Payload 69

- Message: `b80f65a2-a0e2-491b-9206-2f9f388ccef4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `signals.py`, `src/aletheia_forensis/quality/ec.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Tuple

from .errors import PolicyPenaltyConfigError
from .signals import extract_visual_signals, extract_audio_signals


@dataclass(frozen=True)
class ECResult:
    """
    Evidence Completeness (EC) result.

    - ec is a penalty-based confidence measure in [0.0, 1.0]
    - penalties_applied is explanatory only (policy-driven)
    """
    ec: float
    penalties_applied: Tuple[Dict[str, Any], ...]


def _clamp01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def _get_ec_penalties(policy_snapshot: Any) -> Dict[str, float]:
    """
    EC penalties are policy-driven (LOCKED). No hardcoded penalties.

    Expected:
      - policy_snapshot.ec_penalties  (attribute), OR
      - policy_snapshot["ec_penalties"] (dict-like)
    """
    if hasattr(policy_snapshot, "ec_penalties"):
        val = getattr(policy_snapshot, "ec_penalties")
        if isinstance(val, dict):
            return val

    if isinstance(policy_snapshot, dict) and "ec_penalties" in policy_snapshot:
        val = policy_snapshot["ec_penalties"]
        if isinstance(val, dict):
            return val

    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Stepwise EC implementation:
    - Start ec at 1.0
    - Apply penalties (policy-driven) for:
        - missing_primary_video_stream
        - missing_video_decode_error_probe
        - missing_video_corruption_probe
        - missing_primary_audio_stream
    """
    penalties = _get_ec_penalties(policy_snapshot)

    visual = extract_visual_signals(evidence_object)
    audio = extract_audio_signals(evidence_object)

    ec = 1.0
    applied: list[Dict[str, Any]] = []

    def apply(code: str, meta: Dict[str, Any]) -> None:
        nonlocal ec
        if code not in penalties:
            return
        p = float(penalties[code])
        ec = _clamp01(ec - p)
        applied.append({"code": code, "penalty": p, "meta": meta})

    # 1) Missing primary video stream
    vps = visual.get("primary_stream", {})
    missing_primary_video = not (isinstance(vps, dict) and vps.get("present", False))
    if missing_primary_video:
        apply(
            "missing_primary_video_stream",
            {"reason": vps.get("reason") if isinstance(vps, dict) else "unknown"},
        )

    # 2) Missing video decode error probe
    vdec = visual.get("decode_errors", {})
    missing_video_decode_probe = isinstance(vdec, dict) and not vdec.get("present", False)
    if missing_video_decode_probe:
        apply(
            "missing_video_decode_error_probe",
            {"reason": vdec.get("reason")},
        )

    # 3) Missing video corruption probe
    vcorr = visual.get("corruption", {})
    missing_video_corruption_probe = isinstance(vcorr, dict) and not vcorr.get("present", False)
    if missing_video_corruption_probe:
        apply(
            "missing_video_corruption_probe",
            {"reason": vcorr.get("reason")},
        )

    # 4) Missing primary audio stream
    aps = audio.get("primary_stream", {})
    missing_primary_audio = not (isinstance(aps, dict) and aps.get("present", False))
    if missing_primary_audio:
        apply(
            "missing_primary_audio_stream",
            {"reason": aps.get("reason") if isinstance(aps, dict) else "unknown"},
        )

    return ECResult(ec=ec, penalties_applied=tuple(applied))

```

## Payload 70

- Message: `b80f65a2-a0e2-491b-9206-2f9f388ccef4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=True)  # audio is None in _FakeEvidence
    policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.80
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_audio_stream"

```

## Payload 71

- Message: `b80f65a2-a0e2-491b-9206-2f9f388ccef4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 72

- Message: `b84f3cda-0995-44cb-9d39-3de9b5c924af` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/compare_build.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import replace

from .compare import ComparableQuality, compare_quality
from .enums import ComparisonOutcome, SafetyDisposition
from .object import QualityObject


def compare_quality_objects(*, left: QualityObject, right: QualityObject) -> QualityObject:
    """
    Pairwise comparison (locked):

    Returns a NEW QualityObject for 'left' with:
      - comparison_outcome set relative to 'right'
      - safety_disposition escalated if outcome UNKNOWN

    Does not mutate inputs.
    """
    outcome = compare_quality(
        left=ComparableQuality(pq=left.pq, ec=left.ec),
        right=ComparableQuality(pq=right.pq, ec=right.ec),
    )

    if outcome == ComparisonOutcome.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = left.safety_disposition

    # Rebuild a new QualityObject deterministically with updated outcome/safety.
    return QualityObject(
        schema_version=left.schema_version,
        evidence_ids=left.evidence_ids,
        evidence_snapshot_id=left.evidence_snapshot_id,
        policy_snapshot_id=left.policy_snapshot_id,
        pq=left.pq,
        ec=left.ec,
        comparison_outcome=outcome,
        safety_disposition=safety,
        determinism_envelope=left.determinism_envelope,
    )

```

## Payload 73

- Message: `b84f3cda-0995-44cb-9d39-3de9b5c924af` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_compare_build_min.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.compare_build import compare_quality_objects
from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition, ComparisonOutcome
from aletheia_forensis.quality.object import QualityObject
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


def _qo(pq: PQLevel, ec: float) -> QualityObject:
    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "extractor_binary_hash": "blake3:" + ("b" * 64),
        "extractor_config_hash": "blake3:" + ("c" * 64),
    }
    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=("blake3:" + ("a" * 64),),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        pq=pq,
        ec=ec,
        comparison_outcome=None,
        safety_disposition=SafetyDisposition.SAFE_FOR_ACTION,
        determinism_envelope=determinism,
    )


def test_compare_build_sets_outcome_and_updates_id():
    left = _qo(PQLevel.HIGH, 0.5)
    right = _qo(PQLevel.MEDIUM, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.WINNER
    assert out.quality_object_id != left.quality_object_id


def test_compare_build_escalates_on_unknown():
    left = _qo(PQLevel.UNKNOWN, 1.0)
    right = _qo(PQLevel.HIGH, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.UNKNOWN
    assert out.safety_disposition == SafetyDisposition.REQUIRES_ESCALATION

```

## Payload 74

- Message: `b84f3cda-0995-44cb-9d39-3de9b5c924af` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_build_min.py

```

## Payload 75

- Message: `c1416ef6-7fe4-45ae-a22b-1c639b1ab17e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/quality/object.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional
import json

from aletheia_forensis.core.ids import HASH_PREFIX_BLAKE3
from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.core.serialization import canonical_json_bytes

from .schema import QUALITY_SCHEMA_VERSION
from .enums import PQLevel, ComparisonOutcome, SafetyDisposition
from .errors import SchemaVersionError


class QualityObject:
    """
    Authoritative QualityObject for Subsystem 3 (PQ / EC).

    Immutable, deterministic, schema-bound.
    """

    def __init__(
        self,
        *,
        schema_version: str,
        evidence_ids: Iterable[str],
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        pq: PQLevel,
        ec: float,
        comparison_outcome: Optional[ComparisonOutcome],
        safety_disposition: SafetyDisposition,
        determinism_envelope: Dict[str, Any],
    ):
        if schema_version != QUALITY_SCHEMA_VERSION:
            raise SchemaVersionError(
                f"Unsupported QualityObject schema_version: {schema_version}"
            )

        self.schema_version = schema_version
        self.evidence_ids = tuple(sorted(evidence_ids))
        self.evidence_snapshot_id = evidence_snapshot_id
        self.policy_snapshot_id = policy_snapshot_id
        self.pq = pq
        self.ec = float(ec)
        self.comparison_outcome = comparison_outcome
        self.safety_disposition = safety_disposition
        self.determinism_envelope = determinism_envelope

        self.quality_object_id = self._compute_id()

    def _canonical_dict(self) -> Dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "evidence_ids": self.evidence_ids,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "pq": self.pq.value,
            "ec": self.ec,
            "comparison_outcome": (
                self.comparison_outcome.value
                if self.comparison_outcome is not None
                else None
            ),
            "safety_disposition": self.safety_disposition.value,
            "determinism_envelope": self.determinism_envelope,
        }

    def _compute_id(self) -> str:
        canonical_bytes = canonical_json_bytes(self._canonical_dict())
        digest = blake3_hash(canonical_bytes)
        return f"{HASH_PREFIX_BLAKE3}{digest}"

    def to_dict(self) -> Dict[str, Any]:
        d = self._canonical_dict()
        d["quality_object_id"] = self.quality_object_id
        return d

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2, sort_keys=True)

```

## Payload 76

- Message: `c1416ef6-7fe4-45ae-a22b-1c639b1ab17e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/ids.py`
- Redactions: 0

```python
HASH_PREFIX_BLAKE3 = "blake3:"

```

## Payload 77

- Message: `c1416ef6-7fe4-45ae-a22b-1c639b1ab17e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/ids.py`, `src/aletheia_forensis/core/hashing.py`
- Redactions: 0

```python
from __future__ import annotations

from blake3 import blake3


def blake3_hash(data: bytes) -> str:
    """
    Deterministic blake3 hex digest for bytes-like input.
    """
    if not isinstance(data, (bytes, bytearray, memoryview)):
        raise TypeError(f"blake3_hash expects bytes-like, got {type(data)}")
    return blake3(bytes(data)).hexdigest()

```

## Payload 78

- Message: `c1416ef6-7fe4-45ae-a22b-1c639b1ab17e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/core/ids.py`, `src/aletheia_forensis/core/hashing.py`, `src/aletheia_forensis/core/serialization.py`
- Redactions: 0

```python
from __future__ import annotations

import json
from typing import Any


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Canonical JSON bytes used for deterministic hashing.
    """
    return json.dumps(
        obj,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")

```

## Payload 79

- Message: `c1416ef6-7fe4-45ae-a22b-1c639b1ab17e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/core/serialization.py`
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.object import QualityObject; print('IMPORT_OK')"

```

## Payload 80

- Message: `c60d237c-d227-4195-b033-52d5e05e3c39` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.quality.ec import compute_ec
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self):
        # minimal fields required by extract_visual_signals
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = None
        self.corruption_detected = None


class _FakeAudio:
    def __init__(self):
        # minimal fields required by extract_audio_signals
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = None
        self.dropouts_detected = None


class _FakeEvidence:
    def __init__(self, *, has_video: bool, has_audio: bool):
        self.primary_video_stream = _FakeVideo() if has_video else None
        self.primary_audio_stream = _FakeAudio() if has_audio else None


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = _PolicyAttr({"missing_primary_video_stream": 0.25})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.75
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"


def test_ec_does_not_apply_penalty_if_policy_omits_code():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = _PolicyAttr({})  # no penalty for this code

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 1.0
    assert r.penalties_applied == ()


def test_ec_hard_stops_if_policy_has_no_ec_penalties():
    ev = _FakeEvidence(has_video=False, has_audio=False)
    policy = {}  # dict-like but missing ec_penalties

    with pytest.raises(PolicyPenaltyConfigError):
        compute_ec(evidence_object=ev, policy_snapshot=policy)


def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
    # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
    ev = _FakeEvidence(has_video=True, has_audio=False)
    policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_decode_error_probe"


def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
    # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
    ev = _FakeEvidence(has_video=True, has_audio=False)
    policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.90
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_video_corruption_probe"


def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=True, has_audio=False)  # no audio stream
    policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.80
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_audio_stream"


def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
    # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
    ev = _FakeEvidence(has_video=True, has_audio=True)
    policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.85
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_audio_decode_error_probe"

```

## Payload 81

- Message: `c60d237c-d227-4195-b033-52d5e05e3c39` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 82

- Message: `cfc11a4e-2ba6-4970-b2b8-26f46f86ff8e` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_object_schema_v1.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.validate import validate_quality_object_strict
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


class _FakeVideo:
    def __init__(self):
        self.codec = "h264"
        self.width = 1920
        self.height = 1080
        self.pixel_format = "yuv420p"
        self.bit_depth = 8
        self.color_space = None
        self.color_transfer = None
        self.color_primaries = None
        self.decode_errors = 0
        self.corruption_detected = False


class _FakeAudio:
    def __init__(self):
        self.codec = "aac"
        self.channels = 2
        self.channel_layout = "stereo"
        self.sample_rate = 48000
        self.bit_depth = 16
        self.decode_errors = 0
        self.dropouts_detected = False


class _FakeEvidence:
    def __init__(self):
        self.primary_video_stream = _FakeVideo()
        self.primary_audio_stream = _FakeAudio()


class _FakePolicy:
    def __init__(self):
        # Provide all codes used by current EC; set to zero for this schema test.
        self.ec_penalties = {
            "missing_primary_video_stream": 0.0,
            "missing_video_decode_error_probe": 0.0,
            "missing_video_corruption_probe": 0.0,
            "missing_primary_audio_stream": 0.0,
            "missing_audio_decode_error_probe": 0.0,
            "missing_audio_dropout_probe": 0.0,
        }


def _fake_id(ch: str) -> str:
    return "blake3:" + (ch * 64)[:64]


def test_quality_object_schema_v1_validation_passes():
    ev = _FakeEvidence()
    policy = _FakePolicy()

    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": _fake_id("e"),
        "policy_snapshot_id": _fake_id("p"),
        "extractor_binary_hash": _fake_id("b"),
        "extractor_config_hash": _fake_id("c"),
    }

    qo = build_quality_object(
        evidence_object=ev,
        evidence_object_id=_fake_id("a"),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        policy_snapshot=policy,
        prior_pq=None,
        comparison_outcome=None,
        determinism_envelope=determinism,
    )

    validate_quality_object_strict(qo.to_dict())

```

## Payload 83

- Message: `cfc11a4e-2ba6-4970-b2b8-26f46f86ff8e` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_object_schema_v1.py

```

## Payload 84

- Message: `df6cb12d-cc04-43c4-b277-9d87d123e010` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_compare_build_min.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.compare_build import compare_quality_objects
from aletheia_forensis.quality.enums import PQLevel, SafetyDisposition, ComparisonOutcome
from aletheia_forensis.quality.object import QualityObject
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION


def _qo(pq: PQLevel, ec: float) -> QualityObject:
    determinism = {
        "schema_version": QUALITY_SCHEMA_VERSION,
        "evidence_snapshot_id": "blake3:" + ("e" * 64),
        "policy_snapshot_id": "blake3:" + ("p" * 64),
        "extractor_binary_hash": "blake3:" + ("b" * 64),
        "extractor_config_hash": "blake3:" + ("c" * 64),
    }
    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=("blake3:" + ("a" * 64),),
        evidence_snapshot_id=determinism["evidence_snapshot_id"],
        policy_snapshot_id=determinism["policy_snapshot_id"],
        pq=pq,
        ec=ec,
        comparison_outcome=None,
        safety_disposition=SafetyDisposition.SAFE_FOR_ACTION,
        determinism_envelope=determinism,
    )


def test_compare_build_sets_outcome_and_updates_id_and_binds_comparator():
    left = _qo(PQLevel.HIGH, 0.5)
    right = _qo(PQLevel.MEDIUM, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.WINNER
    assert out.quality_object_id != left.quality_object_id
    assert out.determinism_envelope["compared_against_quality_object_id"] == right.quality_object_id


def test_compare_build_escalates_on_unknown_and_binds_comparator():
    left = _qo(PQLevel.UNKNOWN, 1.0)
    right = _qo(PQLevel.HIGH, 1.0)

    out = compare_quality_objects(left=left, right=right)

    assert out.comparison_outcome == ComparisonOutcome.UNKNOWN
    assert out.safety_disposition == SafetyDisposition.REQUIRES_ESCALATION
    assert out.determinism_envelope["compared_against_quality_object_id"] == right.quality_object_id

```

## Payload 85

- Message: `df6cb12d-cc04-43c4-b277-9d87d123e010` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_build_min.py

```

## Payload 86

- Message: `e26295dd-7f1d-4d0b-8fe5-3e1e364ebca4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/compare.py`, `src/aletheia_forensis/quality/compare.py`
- Redactions: 0

```python
from __future__ import annotations

from dataclasses import dataclass

from .enums import PQLevel, ComparisonOutcome


def _pq_rank(pq: PQLevel) -> int:
    # Higher is better
    return {
        PQLevel.UNKNOWN: 0,
        PQLevel.LOW: 1,
        PQLevel.MEDIUM: 2,
        PQLevel.HIGH: 3,
    }[pq]


@dataclass(frozen=True)
class ComparableQuality:
    pq: PQLevel
    ec: float


def compare_quality(*, left: ComparableQuality, right: ComparableQuality) -> ComparisonOutcome:
    """
    Locked comparison rules.

    Allowed outcomes:
      - WINNER
      - LOSER
      - INDISTINGUISHABLE
      - UNKNOWN
    """
    # evidence insufficient
    if left.pq == PQLevel.UNKNOWN or right.pq == PQLevel.UNKNOWN:
        return ComparisonOutcome.UNKNOWN

    # PQ decides
    lr = _pq_rank(left.pq)
    rr = _pq_rank(right.pq)
    if lr != rr:
        return ComparisonOutcome.WINNER if lr > rr else ComparisonOutcome.LOSER

    # EC decides
    if left.ec > right.ec:
        return ComparisonOutcome.WINNER
    if left.ec < right.ec:
        return ComparisonOutcome.LOSER

    return ComparisonOutcome.INDISTINGUISHABLE

```

## Payload 87

- Message: `e26295dd-7f1d-4d0b-8fe5-3e1e364ebca4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_compare_min.py`
- Redactions: 0

```python
from __future__ import annotations

from aletheia_forensis.quality.compare import ComparableQuality, compare_quality
from aletheia_forensis.quality.enums import PQLevel, ComparisonOutcome


def test_compare_quality_pq_dominates_ec():
    left = ComparableQuality(pq=PQLevel.HIGH, ec=0.10)
    right = ComparableQuality(pq=PQLevel.MEDIUM, ec=1.00)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.WINNER


def test_compare_quality_ec_breaks_tie_when_pq_equal():
    left = ComparableQuality(pq=PQLevel.MEDIUM, ec=0.90)
    right = ComparableQuality(pq=PQLevel.MEDIUM, ec=0.80)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.WINNER


def test_compare_quality_unknown_when_either_pq_unknown():
    left = ComparableQuality(pq=PQLevel.UNKNOWN, ec=1.00)
    right = ComparableQuality(pq=PQLevel.HIGH, ec=1.00)

    assert compare_quality(left=left, right=right) == ComparisonOutcome.UNKNOWN

```

## Payload 88

- Message: `e26295dd-7f1d-4d0b-8fe5-3e1e364ebca4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_compare_min.py

```

## Payload 89

- Message: `e751b20e-2026-4ee5-b6d3-3070af3ee880` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/tests/test_quality_ec_min.py`
- Redactions: 0

```python
from __future__ import annotations

import pytest

from aletheia_forensis.quality.ec import compute_ec
from aletheia_forensis.quality.errors import PolicyPenaltyConfigError


class _FakeVideo:
    def __init__(self, *, present: bool):
        if present:
            # minimal fields required by extract_visual_signals
            self.codec = "h264"
            self.width = 1920
            self.height = 1080
            self.pixel_format = "yuv420p"
            self.bit_depth = 8
            self.color_space = None
            self.color_transfer = None
            self.color_primaries = None
            self.decode_errors = None
            self.corruption_detected = None
        else:
            # evidence_object.primary_video_stream == None triggers missing
            pass


class _FakeEvidence:
    def __init__(self, *, has_video: bool):
        self.primary_video_stream = _FakeVideo(present=True) if has_video else None
        self.primary_audio_stream = None  # not used in EC min


class _PolicyAttr:
    def __init__(self, penalties):
        self.ec_penalties = penalties


def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
    ev = _FakeEvidence(has_video=False)
    policy = _PolicyAttr({"missing_primary_video_stream": 0.25})

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 0.75
    assert len(r.penalties_applied) == 1
    assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"


def test_ec_does_not_apply_penalty_if_policy_omits_code():
    ev = _FakeEvidence(has_video=False)
    policy = _PolicyAttr({})  # no penalty for this code

    r = compute_ec(evidence_object=ev, policy_snapshot=policy)

    assert r.ec == 1.0
    assert r.penalties_applied == ()


def test_ec_hard_stops_if_policy_has_no_ec_penalties():
    ev = _FakeEvidence(has_video=False)
    policy = {}  # dict-like but missing ec_penalties

    with pytest.raises(PolicyPenaltyConfigError):
        compute_ec(evidence_object=ev, policy_snapshot=policy)

```

## Payload 90

- Message: `e751b20e-2026-4ee5-b6d3-3070af3ee880` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/tests/test_quality_ec_min.py

```

## Payload 91

- Message: `eb045075-b8fd-45a6-be6a-f6a520c60617` (assistant, channel final)
- Language: `python`
- Nearby path hints: `quality/build.py`, `src/aletheia_forensis/quality/build.py`
- Redactions: 0

```python
from __future__ import annotations

from typing import Any, Dict, Optional, Tuple

from .enums import PQLevel, SafetyDisposition, ComparisonOutcome
from .object import QualityObject
from .pq import derive_pq
from .ec import compute_ec
from .schema import QUALITY_SCHEMA_VERSION


def build_quality_object(
    *,
    evidence_object: Any,
    evidence_object_id: str,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    policy_snapshot: Any,
    prior_pq: Optional[PQLevel] = None,
    comparison_outcome: Optional[ComparisonOutcome] = None,
    determinism_envelope: Dict[str, Any],
) -> QualityObject:
    """
    Minimal builder for a single file's quality assessment.

    This builder does NOT infer IDs from descriptive data or guessed attributes.
    evidence_object_id must be supplied explicitly.
    """
    pq_res = derive_pq(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
        prior_pq=prior_pq,
    )
    ec_res = compute_ec(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
    )

    if pq_res.pq == PQLevel.UNKNOWN:
        safety = SafetyDisposition.REQUIRES_ESCALATION
    else:
        safety = SafetyDisposition.SAFE_FOR_ACTION

    return QualityObject(
        schema_version=QUALITY_SCHEMA_VERSION,
        evidence_ids=(evidence_object_id,),
        evidence_snapshot_id=evidence_snapshot_id,
        policy_snapshot_id=policy_snapshot_id,
        pq=pq_res.pq,
        ec=ec_res.ec,
        comparison_outcome=comparison_outcome,
        safety_disposition=safety,
        determinism_envelope=determinism_envelope,
    )

```

## Payload 92

- Message: `eb045075-b8fd-45a6-be6a-f6a520c60617` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/python -c "from aletheia_forensis.quality.build import build_quality_object; print('QUALITY_BUILD_V2_OK')"

```

## Payload 93

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/quality/

```

## Payload 94

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
quality/
├── __init__.py
├── enums.py              # PQ levels, outcomes, safety dispositions
├── signals.py            # Signal extraction from EvidenceObjects
├── pq.py                 # PQ derivation + monotonicity enforcement
├── ec.py                 # EC penalty computation (policy-driven)
├── compare.py            # Comparison logic (PQ → EC → tie/unknown)
├── object.py             # QualityObject construction & validation
├── errors.py             # Hard-stop exceptions mapped to stop-states
└── schema.py             # Schema version constants + validators

```

## Payload 95

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `pq.py`, `ec.py`, `compare.py`, `object.py`, `errors.py`, `schema.py`
- Redactions: 0

```python
# enums.py

from enum import Enum

class PQLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    UNKNOWN = "UNKNOWN"


class ComparisonOutcome(str, Enum):
    WINNER = "WINNER"
    LOSER = "LOSER"
    INDISTINGUISHABLE = "INDISTINGUISHABLE"
    UNKNOWN = "UNKNOWN"


class SafetyDisposition(str, Enum):
    SAFE_FOR_ACTION = "SAFE_FOR_ACTION"
    REQUIRES_ESCALATION = "REQUIRES_ESCALATION"

```

## Payload 96

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `enums.py`
- Redactions: 0

```python
# signals.py

def extract_visual_signals(evidence_object):
    """
    Returns a dict of visual PQ signals derived ONLY from EvidenceObject.
    Missing required signals must be explicitly marked missing.
    """
    ...


def extract_audio_signals(evidence_object):
    """
    Secondary signals. Must not override visual dominance.
    """
    ...

```

## Payload 97

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# pq.py

from .enums import PQLevel
from .errors import PQMonotonicityViolation

def derive_pq(
    *,
    evidence_object,
    prior_pq: PQLevel | None,
    policy_snapshot
) -> PQLevel:
    """
    - Uses visual signals as dominant
    - Returns UNKNOWN if minimum evidence unmet
    - Enforces monotonicity
    """

```

## Payload 98

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `pq.py`
- Redactions: 0

```python
if prior_pq and new_pq < prior_pq:
    raise PQMonotonicityViolation(
        prior=prior_pq,
        attempted=new_pq
    )

```

## Payload 99

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `pq.py`
- Redactions: 0

```text
HALT_STRUCTURAL

```

## Payload 100

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# ec.py

def compute_ec(
    *,
    evidence_object,
    policy_snapshot
) -> float:
    """
    - Starts from 1.0
    - Applies penalties ONLY defined in policy
    - Missing probes, ambiguity, unreadable streams
    - No hardcoded penalty values
    """

```

## Payload 101

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `ec.py`
- Redactions: 0

```python
# compare.py

from .enums import ComparisonOutcome

def compare_quality(
    *,
    left_qo,
    right_qo
) -> ComparisonOutcome:
    """
    Applies locked comparison rules in strict order.
    """

```

## Payload 102

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `compare.py`
- Redactions: 0

```python
# object.py

from .enums import SafetyDisposition

def build_quality_object(
    *,
    evidence_object,
    evidence_snapshot_id,
    policy_snapshot_id,
    pq,
    ec,
    comparison_outcome=None
):
    """
    Produces a schema-valid, deterministic QualityObject.
    """

```

## Payload 103

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `object.py`
- Redactions: 0

```python
SAFE_FOR_ACTION:
    pq != UNKNOWN
    comparison_outcome in {WINNER, LOSER}
    no conflicts
    no ambiguity

Else:
    REQUIRES_ESCALATION

```

## Payload 104

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# errors.py

class PQMonotonicityViolation(Exception):
    stop_state = "HALT_STRUCTURAL"

class SchemaVersionError(Exception):
    stop_state = "HALT_STRUCTURAL"

class PolicyMismatchError(Exception):
    stop_state = "HALT_STRUCTURAL"

```

## Payload 105

- Message: `f13d0cc0-2de4-4dab-b24b-86833e4c3dbb` (assistant, channel final)
- Language: `python`
- Nearby path hints: `errors.py`
- Redactions: 0

```python
# schema.py

QUALITY_SCHEMA_VERSION = "QualityObjectSchema:1"

def validate_schema(obj):
    ...

```

## Payload 106

- Message: `f2c9b3fe-5d9d-4cf5-a28b-7af2270c1f7c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -L 5 src/aletheia_forensis

```

## Payload 107

- Message: `f2c9b3fe-5d9d-4cf5-a28b-7af2270c1f7c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree -a -L 5 src/aletheia_forensis/quality

```

## Payload 108

- Message: `f2c9b3fe-5d9d-4cf5-a28b-7af2270c1f7c` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
────────────────────────────────────────
AUTHORITATIVE SOURCE TREE (AS OF CHAT 3c START)
────────────────────────────────────────

<PASTE TREE OUTPUT HERE>

```

## Payload 109

- Message: `ffa50518-8dd2-4978-a2d0-a8345bea4ab4` (assistant, channel final)
- Language: `python`
- Nearby path hints: none
- Redactions: 0

```python
# src/aletheia_forensis/quality/signals.py

from __future__ import annotations

from typing import Any, Dict, Optional


# ──────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────

def _missing(reason: str) -> Dict[str, Any]:
    return {
        "present": False,
        "reason": reason,
    }


def _present(**fields: Any) -> Dict[str, Any]:
    d = {"present": True}
    d.update(fields)
    return d


# ──────────────────────────────────────────────────────────────
# Visual signal extraction
# ──────────────────────────────────────────────────────────────

def extract_visual_signals(evidence_object) -> Dict[str, Any]:
    """
    Extract authoritative visual PQ signals from an EvidenceObject.

    Returns a dict with explicit presence / absence markers.
    No normalization, ranking, or scoring occurs here.
    """

    video = evidence_object.primary_video_stream

    if video is None:
        return {
            "primary_stream": _missing("no_primary_video_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=video.codec,
            width=video.width,
            height=video.height,
            pixel_format=video.pixel_format,
            bit_depth=video.bit_depth,
            color_space=video.color_space,
            color_transfer=video.color_transfer,
            color_primaries=video.color_primaries,
        )
    }

    # Structural / integrity defects
    if video.decode_errors is not None:
        signals["decode_errors"] = _present(
            count=video.decode_errors
        )
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    if video.corruption_detected is not None:
        signals["corruption"] = _present(
            detected=bool(video.corruption_detected)
        )
    else:
        signals["corruption"] = _missing("corruption_probe_missing")

    return signals


# ──────────────────────────────────────────────────────────────
# Audio signal extraction (secondary)
# ──────────────────────────────────────────────────────────────

def extract_audio_signals(evidence_object) -> Dict[str, Any]:
    """
    Extract authoritative audio PQ signals from an EvidenceObject.

    Audio is secondary and must never override visual dominance.
    """

    audio = evidence_object.primary_audio_stream

    if audio is None:
        return {
            "primary_stream": _missing("no_primary_audio_stream"),
        }

    signals: Dict[str, Any] = {
        "primary_stream": _present(
            codec=audio.codec,
            channels=audio.channels,
            channel_layout=audio.channel_layout,
            sample_rate=audio.sample_rate,
            bit_depth=audio.bit_depth,
        )
    }

    # Integrity defects
    if audio.decode_errors is not None:
        signals["decode_errors"] = _present(
            count=audio.decode_errors
        )
    else:
        signals["decode_errors"] = _missing("decode_error_probe_missing")

    if audio.dropouts_detected is not None:
        signals["dropouts"] = _present(
            detected=bool(audio.dropouts_detected)
        )
    else:
        signals["dropouts"] = _missing("dropout_probe_missing")

    return signals

```