# EC repairs, missing stream evidence and header schema

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `1d924f00-3026-4389-ac16-2eaf9dabaa90`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 29, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 87, in run_quality_snapshot
    qo = build_quality_object(**kwargs)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 34, in build_quality_object
    ec_res = compute_ec(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 41, in compute_ec
    penalties = _get_ec_penalties(policy_snapshot)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 35, in _get_ec_penalties
    raise PolicyPenaltyConfigError(
        "PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties'])."
    )
aletheia_forensis.quality.errors.PolicyPenaltyConfigError: PolicySnapshot does not expose ec_penalties (expected .ec_penalties or ['ec_penalties']).
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d5fb2197-7be2-4e78-938b-f8e4d1c53fd4`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [
    load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS
]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 31, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 26, in run_quality_snapshot
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 8, in <module>
    from .ec import compute_ec
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/ec.py", line 6, in <module>
    from .enums import ECLevel
ImportError: cannot import name 'ECLevel' from 'aletheia_forensis.quality.enums' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/enums.py)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5a757a67-4f1f-4986-9549-1634e5d4bc8b`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,240p' src/aletheia_forensis/quality/enums.py && \
echo "-----" && \
sed -n '1,220p' src/aletheia_forensis/quality/ec.py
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
-----
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Mapping, Optional

from .enums import ECLevel
from .errors import PolicyPenaltyConfigError


@dataclass(frozen=True)
class ECResult:
    ec: ECLevel
    reasons: tuple[str, ...]  # explanatory only; not authoritative evidence


def _get_ec_penalties(policy_snapshot: Any) -> Mapping[str, Any]:
    """
    Policy is authoritative, but dev harnesses may use minimal PolicySnapshots.

    Accepted locations:
      - policy_snapshot.ec_penalties
      - policy_snapshot["ec_penalties"]

    If missing: return empty penalties (permissive default) so quality snapshot
    can run on minimal policies.

    If present but not a mapping: hard-fail.
    """
    penalties: Optional[Any] = None

    if isinstance(policy_snapshot, dict):
        penalties = policy_snapshot.get("ec_penalties")
    else:
        penalties = getattr(policy_snapshot, "ec_penalties", None)

    if penalties is None:
        # Permissive default for minimal policies.
        return {}

    if not isinstance(penalties, Mapping):
        raise PolicyPenaltyConfigError(
            "PolicySnapshot ec_penalties must be a mapping when provided."
        )

    return penalties


def compute_ec(*, evidence_object: Any, policy_snapshot: Any) -> ECResult:
    """
    Compute EC (Edit/Correction cost indicator) using authoritative evidence only.

    Current implementation is minimal:
      - If policy specifies ec_penalties, we apply simple presence-based penalties.
      - If policy does not specify ec_penalties, EC defaults to UNKNOWN with reason.
    """
    penalties = _get_ec_penalties(policy_snapshot)

    # With no penalties configured, we cannot score EC meaningfully.
    if not penalties:
        return ECResult(ec=ECLevel.UNKNOWN, reasons=("ec_penalties_not_configured",))

    # EvidenceObject may be dict-like or object-like. For now, we only check for
    # coarse fields without inference.
    def get_field(name: str) -> Any:
        if isinstance(evidence_object, dict):
            return evidence_object.get(name)
        return getattr(evidence_object, name, None)

    reasons: list[str] = []
    total = 0

    for key, val in penalties.items():
        try:
            weight = int(val)
        except Exception:
            raise PolicyPenaltyConfigError(
                f"ec_penalties values must be int-like, bad value for '{key}': {val!r}"
            )

        present = get_field(key)
        if present:
            total += weight
            reasons.append(f"penalty:{key}:+{weight}")

    # Minimal bucketing (conservative). You can tune later once policy is richer.
    if total <= 0:
        ec = ECLevel.LOW
    elif total <= 2:
        ec = ECLevel.MEDIUM
    else:
        ec = ECLevel.HIGH

    return ECResult(ec=ec, reasons=tuple(reasons))
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `57f917a4-5558-4a91-83c6-a06d1f3cb52a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................F.....FFFFFFFFF. [ 88%]
..............                                                                                               [100%]
===================================================== FAILURES =====================================================
_________________________ test_build_quality_object_sets_evidence_ids_and_is_deterministic _________________________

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
    
>       q1 = build_quality_object(
            evidence_object=ev,
            evidence_object_id="blake3:" + ("a" * 64),
            evidence_snapshot_id=determinism["evidence_snapshot_id"],
            policy_snapshot_id=determinism["policy_snapshot_id"],
            policy_snapshot=policy,
            prior_pq=None,
            comparison_outcome=None,
            determinism_envelope=determinism,
        )

src/aletheia_forensis/tests/test_quality_build_min.py:55: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/quality/build.py:44: in build_quality_object
    return QualityObject(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <aletheia_forensis.quality.object.QualityObject object at 0x7f9794942120>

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
>       self.ec = float(ec)
                  ^^^^^^^^^
E       ValueError: could not convert string to float: <ECLevel.UNKNOWN: 'UNKNOWN'>

src/aletheia_forensis/quality/object.py:45: ValueError
_______________________ test_ec_applies_missing_primary_video_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = _PolicyAttr({"missing_primary_video_stream": 0.25})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.75
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.75
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:53: AssertionError
_______________________________ test_ec_does_not_apply_penalty_if_policy_omits_code ________________________________

    def test_ec_does_not_apply_penalty_if_policy_omits_code():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = _PolicyAttr({})  # no penalty for this code
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 1.0
E       AssertionError: assert <ECLevel.UNKNOWN: 'UNKNOWN'> == 1.0
E        +  where <ECLevel.UNKNOWN: 'UNKNOWN'> = ECResult(ec=<ECLevel.UNKNOWN: 'UNKNOWN'>, reasons=('ec_penalties_not_configured',)).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:64: AssertionError
_________________________________ test_ec_hard_stops_if_policy_has_no_ec_penalties _________________________________

    def test_ec_hard_stops_if_policy_has_no_ec_penalties():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = {}  # dict-like but missing ec_penalties
    
>       with pytest.raises(PolicyPenaltyConfigError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'aletheia_forensis.quality.errors.PolicyPenaltyConfigError'>

src/aletheia_forensis/tests/test_quality_ec_min.py:72: Failed
_____________________ test_ec_applies_missing_video_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
        # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.90
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.9
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:83: AssertionError
______________________ test_ec_applies_missing_video_corruption_probe_penalty_when_configured ______________________

    def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
        # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.90
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.9
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:95: AssertionError
_______________________ test_ec_applies_missing_primary_audio_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=False)  # no audio stream
        policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.80
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.8
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:106: AssertionError
_____________________ test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
        # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=True)
        policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.85
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.85
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:118: AssertionError
_______________________ test_ec_applies_missing_audio_dropout_probe_penalty_when_configured ________________________

    def test_ec_applies_missing_audio_dropout_probe_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=True)  # FakeAudio.dropouts_detected=None
        policy = _PolicyAttr({"missing_audio_dropout_probe": 0.12})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
>       assert r.ec == 0.88
E       AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.88
E        +  where <ECLevel.LOW: 'LOW'> = ECResult(ec=<ECLevel.LOW: 'LOW'>, reasons=()).ec

src/aletheia_forensis/tests/test_quality_ec_min.py:128: AssertionError
_________________________________ test_quality_object_schema_v1_validation_passes __________________________________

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
    
>       qo = build_quality_object(
            evidence_object=ev,
            evidence_object_id=_fake_id("d"),
            evidence_snapshot_id=determinism["evidence_snapshot_id"],
            policy_snapshot_id=determinism["policy_snapshot_id"],
            policy_snapshot=policy,
            prior_pq=None,
            comparison_outcome=None,
            determinism_envelope=determinism,
        )

src/aletheia_forensis/tests/test_quality_object_schema_v1.py:73: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/quality/build.py:44: in build_quality_object
    return QualityObject(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <aletheia_forensis.quality.object.QualityObject object at 0x7f97948c8f30>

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
>       self.ec = float(ec)
                  ^^^^^^^^^
E       ValueError: could not convert string to float: <ECLevel.LOW: 'LOW'>

src/aletheia_forensis/quality/object.py:45: ValueError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_build_min.py::test_build_quality_object_sets_evidence_ids_and_is_deterministic - ValueError: could not convert string to float: <ECLevel.UNKNOWN: 'UNKNOWN'>
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_video_stream_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.75
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_does_not_apply_penalty_if_policy_omits_code - AssertionError: assert <ECLevel.UNKNOWN: 'UNKNOWN'> == 1.0
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_hard_stops_if_policy_has_no_ec_penalties - Failed: DID NOT RAISE <class 'aletheia_forensis.quality.errors.PolicyPenaltyConfigError'>
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_decode_error_probe_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.9
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_corruption_probe_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.9
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_audio_stream_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.8
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.85
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_dropout_probe_penalty_when_configured - AssertionError: assert <ECLevel.LOW: 'LOW'> == 0.88
FAILED src/aletheia_forensis/tests/test_quality_object_schema_v1.py::test_quality_object_schema_v1_validation_passes - ValueError: could not convert string to float: <ECLevel.LOW: 'LOW'>
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a9226ffe-10db-4bad-951e-4c2cd6c4dd8b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
..................................................................................................FF.FFFFF.. [ 88%]
..............                                                                                               [100%]
===================================================== FAILURES =====================================================
_______________________ test_ec_applies_missing_primary_video_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = _PolicyAttr({"missing_primary_video_stream": 0.25})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.75
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:54: AttributeError
_______________________________ test_ec_does_not_apply_penalty_if_policy_omits_code ________________________________

    def test_ec_does_not_apply_penalty_if_policy_omits_code():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = _PolicyAttr({})  # no penalty for this code
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 1.0
>       assert r.penalties_applied == ()
               ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:65: AttributeError
_____________________ test_ec_applies_missing_video_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
        # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.90
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:84: AttributeError
______________________ test_ec_applies_missing_video_corruption_probe_penalty_when_configured ______________________

    def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
        # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.90
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:96: AttributeError
_______________________ test_ec_applies_missing_primary_audio_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=False)  # no audio stream
        policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.80
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:107: AttributeError
_____________________ test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
        # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=True)
        policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.85
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:119: AttributeError
_______________________ test_ec_applies_missing_audio_dropout_probe_penalty_when_configured ________________________

    def test_ec_applies_missing_audio_dropout_probe_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=True)  # FakeAudio.dropouts_detected=None
        policy = _PolicyAttr({"missing_audio_dropout_probe": 0.12})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.88
>       assert len(r.penalties_applied) == 1
                   ^^^^^^^^^^^^^^^^^^^
E       AttributeError: 'ECResult' object has no attribute 'penalties_applied'

src/aletheia_forensis/tests/test_quality_ec_min.py:129: AttributeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_video_stream_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_does_not_apply_penalty_if_policy_omits_code - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_decode_error_probe_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_corruption_probe_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_audio_stream_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_dropout_probe_penalty_when_configured - AttributeError: 'ECResult' object has no attribute 'penalties_applied'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c8d1ee0f-8c9b-4739-b5a0-58e3e6f6a322`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
..................................................................................................F..FFFFF.. [ 88%]
..............                                                                                               [100%]
===================================================== FAILURES =====================================================
_______________________ test_ec_applies_missing_primary_video_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=False, has_audio=False)
        policy = _PolicyAttr({"missing_primary_video_stream": 0.25})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.75
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:55: TypeError
_____________________ test_ec_applies_missing_video_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_video_decode_error_probe_penalty_when_configured():
        # has video stream, but decode_errors probe missing (FakeVideo.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_decode_error_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.90
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_video_decode_error_probe"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:85: TypeError
______________________ test_ec_applies_missing_video_corruption_probe_penalty_when_configured ______________________

    def test_ec_applies_missing_video_corruption_probe_penalty_when_configured():
        # has video stream, but corruption probe missing (FakeVideo.corruption_detected=None)
        ev = _FakeEvidence(has_video=True, has_audio=False)
        policy = _PolicyAttr({"missing_video_corruption_probe": 0.10})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.90
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_video_corruption_probe"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:97: TypeError
_______________________ test_ec_applies_missing_primary_audio_stream_penalty_when_configured _______________________

    def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=False)  # no audio stream
        policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.80
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_primary_audio_stream"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:108: TypeError
_____________________ test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured _____________________

    def test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured():
        # audio stream exists, but decode_errors probe missing (FakeAudio.decode_errors=None)
        ev = _FakeEvidence(has_video=True, has_audio=True)
        policy = _PolicyAttr({"missing_audio_decode_error_probe": 0.15})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.85
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_audio_decode_error_probe"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:120: TypeError
_______________________ test_ec_applies_missing_audio_dropout_probe_penalty_when_configured ________________________

    def test_ec_applies_missing_audio_dropout_probe_penalty_when_configured():
        ev = _FakeEvidence(has_video=True, has_audio=True)  # FakeAudio.dropouts_detected=None
        policy = _PolicyAttr({"missing_audio_dropout_probe": 0.12})
    
        r = compute_ec(evidence_object=ev, policy_snapshot=policy)
    
        assert r.ec == 0.88
        assert len(r.penalties_applied) == 1
>       assert r.penalties_applied[0]["code"] == "missing_audio_dropout_probe"
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: string indices must be integers, not 'str'

src/aletheia_forensis/tests/test_quality_ec_min.py:130: TypeError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_video_stream_penalty_when_configured - TypeError: string indices must be integers, not 'str'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_decode_error_probe_penalty_when_configured - TypeError: string indices must be integers, not 'str'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_video_corruption_probe_penalty_when_configured - TypeError: string indices must be integers, not 'str'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_primary_audio_stream_penalty_when_configured - TypeError: string indices must be integers, not 'str'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_decode_error_probe_penalty_when_configured - TypeError: string indices must be integers, not 'str'
FAILED src/aletheia_forensis/tests/test_quality_ec_min.py::test_ec_applies_missing_audio_dropout_probe_penalty_when_configured - TypeError: string indices must be integers, not 'str'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5d46a437-d94b-4ee7-a6f7-34e6c03b9d3c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a2b9197f-f95a-48fa-921f-7fdcc8ddf095`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
python - <<'PY'
import json
from pathlib import Path

snap = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
root = Path("evidence_store").resolve()

hits = []
for p in root.rglob("*.json"):
    try:
        o = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        continue
    if o.get("evidence_snapshot_id") != snap:
        continue
    if "primary_video_stream" in o or "primary_audio_stream" in o:
        hits.append(str(p))

print("snapshot:", snap)
print("stream_field_hits:", len(hits))
for h in sorted(hits)[:50]:
    print("-", h)
PY
snapshot: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
stream_field_hits: 0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `60bad486-985f-47d2-ba03-3a0af218e28c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20 TB/diagnosis_test"
DEV_DIAGNOSIS_TEST_OK
media_root: /run/media/deck/20 TB/diagnosis_test
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
toolchain_manifest_id: toolchain_dev_diagnosis_test_v1
num_files: 3
ffprobe_available: True
ffprobe_durations (path | raw_seconds | rounded_seconds):
 - /run/media/deck/20 TB/diagnosis_test/Adjustment Bureau, The (2011)/Adjustment Bureau, The (2011).mkv | 6345.014 | 6345
 - /run/media/deck/20 TB/diagnosis_test/Adjustment_Bureau_The_2011_PG-13/Adjustment_Bureau_The_2011_PG-13.mkv | 6352.006 | 6352
 - /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv | 2656.318 | 2656
episodic_candidates (evidence_object_id | reason | path):
 - blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a | duration_weak_window:2656.318s | /run/media/deck/20 TB/diagnosis_test/BONES_S1_D1_B_Title1(main).mkv
doctor_report_id: dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c
doctor_report_path: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json
doctor_findings: 2
doctor_findings_verified: POSSIBLE_EPISODIC_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `499633b7-7692-43f5-92e6-2a6958f64793`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== POLICY SNAPSHOT ===" && \
cat config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json && \
echo -e "\n=== WHERE expected_probes IS USED ===" && \
rg -n "expected_probes" src/aletheia_forensis
=== POLICY SNAPSHOT ===
{"created_utc":"2026-02-03T03:00:15Z","policy":{"expected_probes":[],"notes":"dev_diagnosis_test: /run/media/deck/20 TB/diagnosis_test","policy_snapshot_version":"1.0"},"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"PolicySnapshotSchema:1"}

=== WHERE expected_probes IS USED ===
src/aletheia_forensis/dev_smoke.py
22:        "expected_probes": [],

src/aletheia_forensis/dev_diagnosis_test.py
535:            "expected_probes": [],
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8805a9ed-7dc4-4330-a0aa-95c8fec0fffd`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== REFERENCES TO primary_*_stream ===" && \
rg -n "primary_video_stream|primary_audio_stream" src/aletheia_forensis && \
echo -e "\n=== REFERENCES TO ffprobe IN EVIDENCE PIPELINE ===" && \
rg -n "ffprobe" src/aletheia_forensis/evidence src/aletheia_forensis/runners src/aletheia_forensis/dev_diagnosis_test.py && \
echo -e "\n=== EVIDENCE BUILD ENTRYPOINTS ===" && \
rg -n "def build_evidence_object|build_evidence|persist_evidence|EvidenceObject" src/aletheia_forensis/evidence -S
=== REFERENCES TO primary_*_stream ===
src/aletheia_forensis/quality/signals.py
62:    video = _get_field(evidence_object, "primary_video_stream")
66:            "primary_stream": _missing("no_primary_video_stream"),
112:    audio = _get_field(evidence_object, "primary_audio_stream")
116:            "primary_stream": _missing("no_primary_audio_stream"),

src/aletheia_forensis/quality/ec.py
55:      - missing_primary_video_stream
58:      - missing_primary_audio_stream
72:    video = get_attr(evidence_object, "primary_video_stream")
73:    audio = get_attr(evidence_object, "primary_audio_stream")
91:    apply("missing_primary_video_stream", video is None)
97:    apply("missing_primary_audio_stream", audio is None)

src/aletheia_forensis/dev_smoke_quality.py
34:        self.primary_video_stream = _FakeVideo()
35:        self.primary_audio_stream = _FakeAudio()
42:            "missing_primary_video_stream": 0.0,
45:            "missing_primary_audio_stream": 0.0,

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
35:        self.primary_video_stream = _FakeVideo()
36:        self.primary_audio_stream = _FakeAudio()
42:            "missing_primary_video_stream": 0.0,
45:            "missing_primary_audio_stream": 0.0,

src/aletheia_forensis/tests/test_quality_pq_unknown_minimum_evidence.py
9:        self.primary_video_stream = None  # minimum visual evidence not met
10:        self.primary_audio_stream = None

src/aletheia_forensis/tests/test_quality_build_min.py
35:        self.primary_video_stream = _FakeVideo()
36:        self.primary_audio_stream = _FakeAudio()

src/aletheia_forensis/tests/test_quality_ec_min.py
38:        self.primary_video_stream = _FakeVideo() if has_video else None
39:        self.primary_audio_stream = _FakeAudio() if has_audio else None
47:def test_ec_applies_missing_primary_video_stream_penalty_when_configured():
49:    policy = _PolicyAttr({"missing_primary_video_stream": 0.25})
55:    assert r.penalties_applied[0]["code"] == "missing_primary_video_stream"
100:def test_ec_applies_missing_primary_audio_stream_penalty_when_configured():
102:    policy = _PolicyAttr({"missing_primary_audio_stream": 0.20})
108:    assert r.penalties_applied[0]["code"] == "missing_primary_audio_stream"

src/aletheia_forensis/tests/test_quality_pq_monotonicity.py
27:        self.primary_video_stream = _FakeVideo()
28:        self.primary_audio_stream = None

=== REFERENCES TO ffprobe IN EVIDENCE PIPELINE ===
src/aletheia_forensis/dev_diagnosis_test.py
90:def _ffprobe_probe(path: Path) -> Dict[str, Any]:
92:    Authoritative-derived probe (bytes -> ffprobe).
99:      - chapters: list[dict]  (as returned by ffprobe)
103:        "ffprobe",
130:            "errors": ["ffprobe_not_found"],
141:            "errors": ["ffprobe_returncode_nonzero"],
154:            "errors": ["ffprobe_json_parse_failed"],
388:    ffprobe_available: bool,
418:        # Runtime candidates: authoritative-derived (ffprobe).
419:        if ffprobe_available:
441:                            "Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket.\n"
464:                        "One or more files appear to be episodic/TV-like based on ffprobe-derived metadata "
581:    ffprobe_available = shutil.which("ffprobe") is not None
582:    ffprobe_durations: List[Tuple[str, float, int]] = []
584:    # For episodic detection derived from ffprobe:
613:        if ffprobe_available:
614:            probe = _ffprobe_probe(p)
619:                ffprobe_durations.append((str(p), raw, sec_round))
685:    print("ffprobe_available:", bool(ffprobe_available))
686:    if ffprobe_available:
687:        print("ffprobe_durations (path | raw_seconds | rounded_seconds):")
688:        for path_s, raw_s, sec_s in sorted(ffprobe_durations, key=lambda x: x[0]):
724:        ffprobe_available=ffprobe_available,
754:    if ffprobe_available:

=== EVIDENCE BUILD ENTRYPOINTS ===
src/aletheia_forensis/evidence/gap.py
84:def persist_evidence_gap_immutable(

src/aletheia_forensis/evidence/object.py
16:OBJECT_TYPE = "EvidenceObject"
20:class EvidenceObject:
82:    ) -> "EvidenceObject":
121:def persist_evidence_object_immutable(
124:    obj: EvidenceObject,
137:                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "

src/aletheia_forensis/evidence/snapshot.py
94:def build_evidence_snapshot_manifest(
166:def persist_evidence_snapshot(
180:    manifest = build_evidence_snapshot_manifest(
199:            rebuilt = build_evidence_snapshot_manifest(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `00121c71-2301-4123-8db0-fcef0a3783f7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== EVIDENCE OBJECT IMPLEMENTATION ===" && \
sed -n '1,260p' src/aletheia_forensis/evidence/object.py && \
echo -e "\n=== EVIDENCE SCHEMAS PRESENT ===" && \
find src/aletheia_forensis/evidence -maxdepth 2 -type f -name '*Schema*.json' -print && \
echo -e "\n=== SCHEMA GATE LOOKUP (evidence schema keys) ===" && \
rg -n "EvidenceObjectSchema|evidence.*Schema" src/aletheia_forensis/schema src/aletheia_forensis/evidence -S
=== EVIDENCE OBJECT IMPLEMENTATION ===
# src/aletheia_forensis/evidence/object.py

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

from aletheia_forensis.ids.primitives import blake3_id as blake3_hex
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.storage.atomic import atomic_write_bytes
from aletheia_forensis.storage.locks import file_lock
from aletheia_forensis.util.canonical_json import canonical_json_bytes

SCHEMA_VERSION = "1.0"
OBJECT_TYPE = "EvidenceObject"


@dataclass(frozen=True)
class EvidenceObject:
    schema_version: str
    object_type: str
    evidence_object_id: str

    evidence_snapshot_id: str
    policy_snapshot_id: str

    file_hash: str
    extractor_binary_hash: str
    extractor_config_hash: str

    file_size: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": self.schema_version,
            "object_type": self.object_type,
            "evidence_object_id": self.evidence_object_id,
            "evidence_snapshot_id": self.evidence_snapshot_id,
            "policy_snapshot_id": self.policy_snapshot_id,
            "file_hash": self.file_hash,
            "extractor_binary_hash": self.extractor_binary_hash,
            "extractor_config_hash": self.extractor_config_hash,
        }
        if self.file_size is not None:
            d["file_size"] = self.file_size
        return d

    @staticmethod
    def _material_dict(
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int],
    ) -> Dict[str, Any]:
        d: Dict[str, Any] = {
            "schema_version": SCHEMA_VERSION,
            "object_type": OBJECT_TYPE,
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "file_hash": file_hash,
            "extractor_binary_hash": extractor_binary_hash,
            "extractor_config_hash": extractor_config_hash,
        }
        if file_size is not None:
            d["file_size"] = file_size
        return d

    @classmethod
    def build(
        cls,
        *,
        evidence_snapshot_id: str,
        policy_snapshot_id: str,
        file_hash: str,
        extractor_binary_hash: str,
        extractor_config_hash: str,
        file_size: Optional[int] = None,
    ) -> "EvidenceObject":
        material = cls._material_dict(
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        evidence_object_id = blake3_hex(canonical_json_bytes(material))

        obj = cls(
            schema_version=SCHEMA_VERSION,
            object_type=OBJECT_TYPE,
            evidence_object_id=evidence_object_id,
            evidence_snapshot_id=evidence_snapshot_id,
            policy_snapshot_id=policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor_binary_hash,
            extractor_config_hash=extractor_config_hash,
            file_size=file_size,
        )

        validate_schema_strict("evidence_object", obj.to_dict())
        return obj


def _object_path(evidence_store_root: Path, evidence_object_id: str) -> Path:
    shard = evidence_object_id[:2]
    return (
        evidence_store_root
        / "objects"
        / "blake3"
        / shard
        / f"{evidence_object_id}.json"
    )


def persist_evidence_object_immutable(
    *,
    evidence_store_root: Path,
    obj: EvidenceObject,
) -> Path:
    path = _object_path(evidence_store_root, obj.evidence_object_id)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = canonical_json_bytes(obj.to_dict())

    lock_path = path.with_suffix(path.suffix + ".lock")
    with file_lock(lock_path):
        if path.exists():
            existing = path.read_bytes()
            if existing != data:
                raise RuntimeError(
                    "IMMUTABILITY VIOLATION: EvidenceObject exists with different bytes "
                    f"(evidence_object_id={obj.evidence_object_id})"
                )
            return path

        atomic_write_bytes(path, data)
        return path

=== EVIDENCE SCHEMAS PRESENT ===

=== SCHEMA GATE LOOKUP (evidence schema keys) ===
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4facb6f7-0c84-48f1-afda-bb9d41ba3f73`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== SCHEMA VALIDATOR IMPLEMENTATION ===" && \
sed -n '1,260p' src/aletheia_forensis/schema/validate.py && \
echo -e "\n=== SCHEMA REGISTRY / GATE (where schema_key -> schema file is defined) ===" && \
find src/aletheia_forensis/schema -maxdepth 2 -type f -print && \
echo -e "\n=== FIND WHERE 'evidence_object' SCHEMA KEY IS REGISTERED ===" && \
rg -n "\"evidence_object\"|evidence_object.*Schema|schema_key.*evidence_object|register.*evidence_object" src/aletheia_forensis/schema -S
=== SCHEMA VALIDATOR IMPLEMENTATION ===
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, Set, Tuple

import importlib.resources as pkg_resources
import jsonschema


class SchemaError(ValueError):
    pass


def require_fields(obj: dict, required: set[str], schema_version: str):
    missing = required - obj.keys()
    if missing:
        raise SchemaError(
            f"Schema {schema_version}: missing required fields: {sorted(missing)}"
        )


def reject_unknown_version(version: str, supported: set[str]):
    if version not in supported:
        raise SchemaError(
            f"Unsupported schema_version '{version}', supported={sorted(supported)}"
        )


# schema_key -> (package, filename)
_SCHEMA_FILES: Dict[str, Tuple[str, str]] = {
    # core schema store
    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
    "evidence_gap": ("aletheia_forensis.schema.schemas", "evidence_gap.schema.json"),

    # snapshot-bound descriptive mapping for execution/dry-run surfaces
    "file_location_index": ("aletheia_forensis.schema.schemas", "file_location_index.schema.json"),

    # dupe/mislabel schema store (subsystem 4/5 surfaces)
    "duplicate_object": ("aletheia_forensis.dupe_mislabel.schemas", "duplicate_object.schema.json"),
    "duplicate_cluster": ("aletheia_forensis.dupe_mislabel.schemas", "duplicate_cluster.schema.json"),
    "mislabel_object": ("aletheia_forensis.dupe_mislabel.schemas", "mislabel_object.schema.json"),
    "correction_plan": ("aletheia_forensis.dupe_mislabel.schemas", "correction_plan.schema.json"),

    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "file_location_index": {"1.0"},

    # dupe/mislabel schemas use explicit schema_version strings (not "1.0")
    "duplicate_object": {"DuplicateObjectSchema:1"},
    "duplicate_cluster": {"DuplicateClusterSchema:1"},
    "mislabel_object": {"MislabelObjectSchema:1"},
    "correction_plan": {"CorrectionPlanSchema:1"},

    "operator_scope": {"1.0"},
    "doctor_report": {"1.0"},
    "operator_run": {"1.0"},
}


@lru_cache(maxsize=None)
def _load_schema(schema_key: str) -> Dict[str, Any]:
    if schema_key not in _SCHEMA_FILES:
        raise SchemaError(f"Unknown schema key '{schema_key}'")

    package, filename = _SCHEMA_FILES[schema_key]

    try:
        data = pkg_resources.files(package).joinpath(filename).read_bytes()
    except FileNotFoundError as e:
        raise SchemaError(
            f"Schema file not found for '{schema_key}': {package}:{filename}"
        ) from e

    return json.loads(data.decode("utf-8"))


def validate_schema_strict(schema_key: str, obj: Dict[str, Any]) -> None:
    schema_version = obj.get("schema_version")
    if not isinstance(schema_version, str):
        raise SchemaError("Missing or non-string 'schema_version'")

    supported = _SUPPORTED_VERSIONS.get(schema_key)
    if supported is None:
        raise SchemaError(f"No supported versions configured for '{schema_key}'")
    reject_unknown_version(schema_version, supported)

    schema = _load_schema(schema_key)

    try:
        jsonschema.validate(instance=obj, schema=schema)
    except jsonschema.ValidationError as e:
        raise SchemaError(str(e)) from e

=== SCHEMA REGISTRY / GATE (where schema_key -> schema file is defined) ===
src/aletheia_forensis/schema/validate.py
src/aletheia_forensis/schema/__pycache__/validate.cpython-313.pyc
src/aletheia_forensis/schema/schemas/__init__.py
src/aletheia_forensis/schema/schemas/file_location_index.schema.json
src/aletheia_forensis/schema/schemas/evidence_gap.schema.json
src/aletheia_forensis/schema/schemas/evidence_object.schema.json
src/aletheia_forensis/schema/schemas/identity_object.schema.json
src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json

=== FIND WHERE 'evidence_object' SCHEMA KEY IS REGISTERED ===
src/aletheia_forensis/schema/validate.py
33:    "evidence_object": ("aletheia_forensis.schema.schemas", "evidence_object.schema.json"),
52:    "evidence_object": {"1.0"},
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `585aefe2-cbea-4015-9f5d-8d16bac9935c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== evidence_object.schema.json ===" && \
cat src/aletheia_forensis/schema/schemas/evidence_object.schema.json && \
echo -e "\n=== evidence_gap.schema.json (for comparison) ===" && \
cat src/aletheia_forensis/schema/schemas/evidence_gap.schema.json
=== evidence_object.schema.json ===
{
  "$id": "aletheia-forensis/schemas/evidence_object.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "EvidenceObject (header-only)",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "evidence_object_id",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "file_hash",
    "extractor_binary_hash",
    "extractor_config_hash"
  ],
  "properties": {
    "schema_version": { "type": "string", "pattern": "^1\\.0$" },
    "object_type": { "type": "string", "const": "EvidenceObject" },

    "evidence_object_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "file_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "file_size": { "type": "integer", "minimum": 0 },

    "extractor_binary_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "extractor_config_hash": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    }
  }
}

=== evidence_gap.schema.json (for comparison) ===
{
  "$id": "aletheia-forensis/schemas/evidence_gap.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "EvidenceGap",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "object_type",
    "gap_id",
    "stop_state",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "reason"
  ],
  "properties": {
    "schema_version": { "type": "string", "pattern": "^1\\.0$" },
    "object_type": { "type": "string", "const": "EvidenceGap" },

    "gap_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "stop_state": {
      "type": "string",
      "const": "HALT_STRUCTURAL"
    },

    "evidence_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },
    "policy_snapshot_id": {
      "type": "string",
      "pattern": "^blake3:[a-f0-9]{64}$"
    },

    "reason": { "type": "string", "minLength": 1 }
  }
}
(deck@steamdeck aletheia-forensis)$ 
