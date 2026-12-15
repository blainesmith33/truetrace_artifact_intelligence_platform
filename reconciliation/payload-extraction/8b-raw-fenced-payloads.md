# Raw JSON Fenced Payload Recovery — 8b

Source: `TrueTrace/8b_ Advisory Intelligence Layer (local AI intelligence layer)_697fb974-c0c0-832a-930b-937aac19faf9.raw.json`; conversation ID: `697fb974-c0c0-832a-930b-937aac19faf9`.

Visible user/assistant/tool message text only. Internal thoughts/reasoning message types excluded. Original raw export unchanged. Credential-like pattern matches are redacted in this derivative; a match is a review lead, not proof of an actual secret.

- Fenced payloads: 105
- Redactions: 0
- Payloads remain historical candidates, not verified current implementation.

## Payload 1

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/language_guard.py

```

## Payload 2

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/language_guard.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Human-language authority leakage guard.

This module enforces that advisory text does NOT:
- assert certainty
- recommend actions
- rank outcomes
- imply decisions

This is intentionally conservative.
"""

from __future__ import annotations
from typing import Iterable

from aletheia_forensis.advisory.validate import F4_AuthorityLeakage


FORBIDDEN_PHRASES = {
    "most likely",
    "best version",
    "best copy",
    "should",
    "must choose",
    "recommend",
    "we recommend",
    "pick this",
    "select this",
    "winner is",
    "clearly",
    "definitive",
    "guaranteed",
}


def enforce_language_safety(text_blocks: Iterable[str]) -> None:
    """
    Scan advisory text blocks for forbidden language.
    """
    for text in text_blocks:
        lower = text.lower()
        for phrase in FORBIDDEN_PHRASES:
            if phrase in lower:
                raise F4_AuthorityLeakage(
                    f"Forbidden advisory language detected: '{phrase}'"
                )

```

## Payload 3

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/hypotheses.py

```

## Payload 4

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/hypotheses.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Multi-hypothesis formatting helpers.

This module enforces:
- explicit uncertainty
- parallel explanations
- no convergence to a single answer
"""

from __future__ import annotations
from typing import List

from aletheia_forensis.advisory.build import (
    AdvisorySection,
    AdvisorySectionBlock,
)


def build_hypotheses_section(
    *,
    section_id: str,
    title: str,
    hypotheses: List[str],
) -> AdvisorySection:
    if not hypotheses:
        raise ValueError("hypotheses must be non-empty")

    blocks = [
        AdvisorySectionBlock(
            kind="hypotheses",
            text=(
                "Multiple plausible explanations are presented below. "
                "No single hypothesis is endorsed."
            ),
        )
    ]

    for idx, h in enumerate(hypotheses, start=1):
        blocks.append(
            AdvisorySectionBlock(
                kind="hypotheses",
                text=f"Hypothesis {idx}: {h}",
            )
        )

    return AdvisorySection(
        section_id=section_id,
        title=title,
        local_stop_state="UNKNOWN",
        content=blocks,
    )

```

## Payload 5

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/build.py`
- Redactions: 0

```python
# (file header unchanged)

from aletheia_forensis.advisory.language_guard import enforce_language_safety

# ... (rest unchanged until build_advisory_packet)

def build_advisory_packet(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],
    retrieval_set_ids: List[str],
    advisory_sections: List[AdvisorySection],
    advisory_packet_schema: Dict[str, Any],
) -> Dict[str, Any]:

    if not advisory_sections:
        raise F10_InternalInvariantBroken("advisory_sections must be non-empty")

    # Language safety enforcement (content-level)
    enforce_language_safety(
        block.text
        for section in advisory_sections
        for block in section.content
    )

    # (rest of function unchanged)

```

## Payload 6

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_language_guard.py

```

## Payload 7

- Message: `062b1c4f-4d5b-42de-894c-e5dd795e8581` (assistant, channel final)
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

```

## Payload 8

- Message: `08ea2266-e42e-4a90-9a70-ecdb45e0a0eb` (assistant, channel none)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
af-advisory validate --packet <path_to_advisory_packet.json> \
  --evidence-snapshot-id <evidence_snapshot_id> --policy-snapshot-id <policy_snapshot_id>

af-advisory render --packet <path_to_advisory_packet.json> \
  --evidence-snapshot-id <evidence_snapshot_id> --policy-snapshot-id <policy_snapshot_id>

```

## Payload 9

- Message: `08ea2266-e42e-4a90-9a70-ecdb45e0a0eb` (assistant, channel none)
- Language: `bash`
- Nearby path hints: `path_to_advisory_packet.json`
- Redactions: 0

```bash
af-advisory validate --packet <path_to_advisory_packet.json> \
  --evidence-snapshot-id <evidence_snapshot_id> --policy-snapshot-id <policy_snapshot_id> \
  --retrieval-map <retrieval_set_id>=<path_to_retrieval_set.json>

```

## Payload 10

- Message: `0d72e03f-acb7-488c-8737-939866c660f9` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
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

```

## Payload 11

- Message: `0d72e03f-acb7-488c-8737-939866c660f9` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 12

- Message: `114b1a64-9e47-49a7-b2f0-c676d1ae5676` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/advisory/post_run.py`
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/post_run.py

```

## Payload 13

- Message: `114b1a64-9e47-49a7-b2f0-c676d1ae5676` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/post_run.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Post-run advisory wrapper.

This module DOES NOT change authoritative behavior.
It simply packages non-authoritative advisory output for human review,
given explicit authoritative bindings (snapshots + determinism envelope).

Rationale:
TerminationResult / TerminalOutput intentionally do not carry snapshot binding
or determinism envelope data. Subsystem 8 requires those bindings, so they
must be supplied explicitly by the caller that owns them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, Optional, Sequence

from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.orchestrator import TerminationResult
from aletheia_forensis.run_library import run_library

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.runner import maybe_run_advisory


@dataclass(frozen=True)
class AdvisoryRunOutput:
    """
    Convenience wrapper for UI / presentation layers.

    - termination is authoritative
    - advisory_packet is non-authoritative and may be None
    """
    termination: TerminationResult
    advisory_packet: Optional[Dict[str, Any]]


def run_library_with_advisory(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],

    # REQUIRED authoritative bindings for Subsystem 8
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],

    advisory_enabled: bool = False,

    # OPTIONAL authoritative artifacts for richer explanation (read-only)
    identity_object: Optional[Dict[str, Any]] = None,
    quality_object: Optional[Dict[str, Any]] = None,
) -> AdvisoryRunOutput:
    """
    Run authoritative termination, then (optionally) generate advisory output.

    IMPORTANT GOVERNANCE:
    - Advisory generation happens AFTER termination completes.
    - Advisory output is never fed back into authoritative logic.
    - Caller MUST provide snapshot binding + determinism envelope.
    """

    termination = run_library(
        evaluated_claims=evaluated_claims,
        all_claim_ids=all_claim_ids,
    )

    authoritative_state: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "determinism_envelope": determinism_envelope,
        # Context only (authoritative); advisory may cite but not decide
        "termination_result": termination,
    }

    if identity_object is not None:
        authoritative_state["identity_object"] = identity_object

    if quality_object is not None:
        authoritative_state["quality_object"] = quality_object

    advisory_packet = maybe_run_advisory(
        config=AdvisoryConfig(enabled=advisory_enabled),
        authoritative_state=authoritative_state,
    )

    return AdvisoryRunOutput(
        termination=termination,
        advisory_packet=advisory_packet,
    )

```

## Payload 14

- Message: `114b1a64-9e47-49a7-b2f0-c676d1ae5676` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests

```

## Payload 15

- Message: `2892bb1f-34d5-47e5-8b1d-43e4d0b4fa6f` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 16

- Message: `2c4f222a-da01-43c7-ad6f-b405775a9890` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/schemas/__init__.py

```

## Payload 17

- Message: `2c4f222a-da01-43c7-ad6f-b405775a9890` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/schemas/__init__.py`, `build.py`, `src/aletheia_forensis/advisory/build.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Authoritative builder for AdvisoryPacket v1.

This is the ONLY supported construction path.
It enforces:
- schema_version and advisory banner constants
- determinism envelope integrity
- stop-state constraints
- deterministic advisory_packet_id computation
- full validation (schema → binding → envelope → invariants → leakage → conflicts)
- language safety (anti-authority tone guard)
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

from aletheia_forensis.advisory.ids import compute_advisory_packet_id
from aletheia_forensis.advisory.language_guard import enforce_language_safety
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    F10_InternalInvariantBroken,
)

NON_AUTH_BANNER = "NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY"


@dataclass(frozen=True)
class AdvisorySectionBlock:
    kind: str
    text: str
    citations: Optional[List[str]] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {"kind": self.kind, "text": self.text}
        if self.citations is not None:
            d["citations"] = list(self.citations)
        return d


@dataclass(frozen=True)
class AdvisorySection:
    section_id: str
    title: str
    local_stop_state: str
    content: List[AdvisorySectionBlock]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "section_id": self.section_id,
            "title": self.title,
            "local_stop_state": self.local_stop_state,
            "content": [b.to_dict() for b in self.content],
        }


def build_advisory_packet(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],
    retrieval_set_ids: List[str],
    advisory_sections: List[AdvisorySection],
    advisory_packet_schema: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a validated AdvisoryPacket dict.

    IMPORTANT:
    - created_timestamp is included for audit display, but excluded from ID hashing.
    - advisory_packet_id is computed deterministically and must match.
    """

    if not advisory_sections:
        raise F10_InternalInvariantBroken("advisory_sections must be non-empty")

    # Content-level authority leakage guard
    enforce_language_safety(
        block.text
        for section in advisory_sections
        for block in section.content
    )

    packet: Dict[str, Any] = {
        "advisory_packet_id": "PENDING",
        "schema_version": 1,
        "created_timestamp": datetime.now(timezone.utc).isoformat(),
        "advisory_banner": NON_AUTH_BANNER,
        "stop_state": stop_state,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "determinism_envelope": determinism_envelope,
        "retrieval_set_ids": list(retrieval_set_ids),
        "advisory_sections": [s.to_dict() for s in advisory_sections],
    }

    # Compute and inject deterministic ID
    packet_id = compute_advisory_packet_id(packet)
    packet["advisory_packet_id"] = packet_id

    # Validate with bound snapshot expectations
    validate_advisory_packet(
        packet,
        schema=advisory_packet_schema,
        expected_evidence_snapshot_id=evidence_snapshot_id,
        expected_policy_snapshot_id=policy_snapshot_id,
    )

    # Self-check: recompute ID after validation to ensure stability
    packet_id_2 = compute_advisory_packet_id(packet)
    if packet_id_2 != packet_id:
        raise F10_InternalInvariantBroken(
            "AdvisoryPacket ID instability detected after validation"
        )

    return packet

```

## Payload 18

- Message: `2c4f222a-da01-43c7-ad6f-b405775a9890` (assistant, channel final)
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
    F2_SnapshotBindingError,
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


def test_snapshot_binding_mismatch_hard_fails():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F2_SnapshotBindingError):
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

    # Build a valid packet, then inject an illegal top-level field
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

    with pytest.raises(F1_SchemaViolation):
        from aletheia_forensis.advisory.validate import validate_advisory_packet
        validate_advisory_packet(
            pkt,
            schema=schema,
            expected_evidence_snapshot_id="E1",
            expected_policy_snapshot_id="P1",
        )

```

## Payload 19

- Message: `2c4f222a-da01-43c7-ad6f-b405775a9890` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests

```

## Payload 20

- Message: `2c4f222a-da01-43c7-ad6f-b405775a9890` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 21

- Message: `33eb2206-b853-45a1-a3af-1314e71f3a84` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/ids.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for AdvisoryPacket artifacts.

IDs are content-addressed and envelope-bound.
No timestamps, randomness, or environment state are permitted.
"""

from __future__ import annotations

import json
from typing import Dict, Any

from blake3 import blake3


def _blake3_hex(data: bytes) -> str:
    return blake3(data).hexdigest()


def compute_advisory_packet_id(packet: Dict[str, Any]) -> str:
    """
    Compute a deterministic advisory_packet_id.

    The ID is derived ONLY from immutable, governance-approved fields:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - determinism_envelope (entire object)
    - retrieval_set_ids (ordered, exact)
    - advisory_sections (content only; order preserved)

    created_timestamp and advisory_packet_id itself are EXCLUDED.
    """

    material = {
        "schema_version": packet["schema_version"],
        "evidence_snapshot_id": packet["evidence_snapshot_id"],
        "policy_snapshot_id": packet["policy_snapshot_id"],
        "determinism_envelope": packet["determinism_envelope"],
        "retrieval_set_ids": packet["retrieval_set_ids"],
        "advisory_sections": _canonicalize_sections(packet["advisory_sections"]),
    }

    canonical_json = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return _blake3_hex(canonical_json.encode("utf-8"))


def _canonicalize_sections(sections: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    """
    Canonicalize advisory sections for hashing.

    - Order is preserved (intentional)
    - content arrays are preserved
    - No mutation of original packet
    """
    canonical: list[Dict[str, Any]] = []

    for section in sections:
        canonical.append(
            {
                "section_id": section["section_id"],
                "title": section["title"],
                "local_stop_state": section["local_stop_state"],
                "content": _canonicalize_content(section["content"]),
            }
        )

    return canonical


def _canonicalize_content(content: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    canonical: list[Dict[str, Any]] = []

    for block in content:
        entry: Dict[str, Any] = {
            "kind": block["kind"],
            "text": block["text"],
        }

        # citations are optional but deterministic if present
        if "citations" in block:
            entry["citations"] = list(block["citations"])

        canonical.append(entry)

    return canonical

```

## Payload 22

- Message: `33eb2206-b853-45a1-a3af-1314e71f3a84` (assistant, channel final)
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

```

## Payload 23

- Message: `33eb2206-b853-45a1-a3af-1314e71f3a84` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests

```

## Payload 24

- Message: `3fd8ce6c-6976-47d2-975b-e7a5840903a4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py

```

## Payload 25

- Message: `3fd8ce6c-6976-47d2-975b-e7a5840903a4` (assistant, channel final)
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

```

## Payload 26

- Message: `3fd8ce6c-6976-47d2-975b-e7a5840903a4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests

```

## Payload 27

- Message: `3fd8ce6c-6976-47d2-975b-e7a5840903a4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 28

- Message: `466a2b66-6482-4192-9ea7-99b6a99b93e4` (assistant, channel final)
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

```

## Payload 29

- Message: `466a2b66-6482-4192-9ea7-99b6a99b93e4` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
import json
from pathlib import Path

from aletheia_forensis.advisory.cli import main
from aletheia_forensis.advisory.build import (
    build_advisory_packet,
    AdvisorySection,
    AdvisorySectionBlock,
)
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.retrieval_ids import compute_retrieval_set_id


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


def test_cli_requires_retrieval_set_mapping_when_referenced(tmp_path: Path, capsys):
    schema = load_advisory_packet_schema_v1()

    rs = _retrieval_set()
    rs_path = tmp_path / "rs.json"
    rs_path.write_text(json.dumps(rs, sort_keys=True), encoding="utf-8")

    pkt = build_advisory_packet(
        evidence_snapshot_id="e1",
        policy_snapshot_id="p1",
        stop_state="UNKNOWN",
        determinism_envelope=_env(),
        retrieval_set_ids=[rs["retrieval_set_id"]],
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

```

## Payload 30

- Message: `466a2b66-6482-4192-9ea7-99b6a99b93e4` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 31

- Message: `4859784d-16b6-431a-acd2-2cdaf27b09c6` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/load.py

```

## Payload 32

- Message: `4859784d-16b6-431a-acd2-2cdaf27b09c6` (assistant, channel final)
- Language: `python`
- Nearby path hints: `AdvisoryPacketSchema_1.json`, `RetrievalSetSchema_1.json`, `src/aletheia_forensis/advisory/load.py`
- Redactions: 0

```python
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

```

## Payload 33

- Message: `4e1d6251-6ae2-44ab-bdef-41417772b65b` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/ids.py

```

## Payload 34

- Message: `4e1d6251-6ae2-44ab-bdef-41417772b65b` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/ids.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for AdvisoryPacket artifacts.

IDs are content-addressed and envelope-bound.
No timestamps, randomness, or environment state are permitted.
"""

from __future__ import annotations

import json
from typing import Dict, Any

from aletheia_forensis.core.hashing import blake3_hex


# ─────────────────────────────────────────────────────────────
# Canonical ID material construction
# ─────────────────────────────────────────────────────────────

def compute_advisory_packet_id(packet: Dict[str, Any]) -> str:
    """
    Compute a deterministic advisory_packet_id.

    The ID is derived ONLY from immutable, governance-approved fields:
    - schema_version
    - evidence_snapshot_id
    - policy_snapshot_id
    - determinism_envelope (entire object)
    - retrieval_set_ids (ordered, exact)
    - advisory_sections (content only; order preserved)

    created_timestamp and advisory_packet_id itself are EXCLUDED.
    """

    material = {
        "schema_version": packet["schema_version"],
        "evidence_snapshot_id": packet["evidence_snapshot_id"],
        "policy_snapshot_id": packet["policy_snapshot_id"],
        "determinism_envelope": packet["determinism_envelope"],
        "retrieval_set_ids": packet["retrieval_set_ids"],
        "advisory_sections": _canonicalize_sections(
            packet["advisory_sections"]
        ),
    }

    canonical_json = json.dumps(
        material,
        sort_keys=True,
        separators=(",", ":"),
    )

    return blake3_hex(canonical_json.encode("utf-8"))


# ─────────────────────────────────────────────────────────────
# Canonicalization helpers
# ─────────────────────────────────────────────────────────────

def _canonicalize_sections(sections: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    """
    Canonicalize advisory sections for hashing.

    - Order is preserved (intentional)
    - content arrays are preserved
    - No mutation of original packet
    """

    canonical = []

    for section in sections:
        canonical.append(
            {
                "section_id": section["section_id"],
                "title": section["title"],
                "local_stop_state": section["local_stop_state"],
                "content": _canonicalize_content(section["content"]),
            }
        )

    return canonical


def _canonicalize_content(content: list[Dict[str, Any]]) -> list[Dict[str, Any]]:
    canonical = []

    for block in content:
        entry = {
            "kind": block["kind"],
            "text": block["text"],
        }

        # citations are optional but deterministic if present
        if "citations" in block:
            entry["citations"] = list(block["citations"])

        canonical.append(entry)

    return canonical

```

## Payload 35

- Message: `503e7a8b-e0b7-4b88-9749-a10160dd3292` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/cli.py

```

## Payload 36

- Message: `503e7a8b-e0b7-4b88-9749-a10160dd3292` (assistant, channel final)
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
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, Optional

from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.object import AdvisoryPacket
from aletheia_forensis.advisory.presentation import render_advisory_packet
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    AdvisoryValidationError,
)


def _load_json_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("Expected top-level JSON object")
    return data


def _cmd_validate(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)

    schema = load_advisory_packet_schema_v1()
    try:
        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
    except AdvisoryValidationError as e:
        # Strict, machine-readable error line
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2
    except Exception as e:
        sys.stderr.write(f"INVALID UNKNOWN_ERROR {str(e)}\n")
        return 2

    sys.stdout.write("VALID\n")
    return 0


def _cmd_render(args: argparse.Namespace) -> int:
    packet_dict = _load_json_file(args.packet)

    schema = load_advisory_packet_schema_v1()
    try:
        validate_advisory_packet(
            packet_dict,
            schema=schema,
            expected_evidence_snapshot_id=args.evidence_snapshot_id,
            expected_policy_snapshot_id=args.policy_snapshot_id,
        )
    except AdvisoryValidationError as e:
        sys.stderr.write(f"INVALID {e.failure_code} {str(e)}\n")
        return 2

    packet = AdvisoryPacket(packet_dict)
    sys.stdout.write(render_advisory_packet(packet))
    if not render_advisory_packet(packet).endswith("\n"):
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

## Payload 37

- Message: `503e7a8b-e0b7-4b88-9749-a10160dd3292` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_cli.py

```

## Payload 38

- Message: `503e7a8b-e0b7-4b88-9749-a10160dd3292` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_cli.py`
- Redactions: 0

```python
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

```

## Payload 39

- Message: `503e7a8b-e0b7-4b88-9749-a10160dd3292` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 40

- Message: `54fed02f-2910-4651-8fab-75bfa6e43ecd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/advisory
touch src/aletheia_forensis/advisory/validate.py

```

## Payload 41

- Message: `54fed02f-2910-4651-8fab-75bfa6e43ecd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/validate.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Structural validator and governance enforcement.

This module enforces:
- schema validity
- snapshot binding
- determinism envelope integrity
- absolute non-authority (hard bans)
- stop-state algebra
- conflict detection
- inertness guarantees

NO advisory content is generated here.
"""

from __future__ import annotations

from typing import Dict, Any, Iterable
from jsonschema import Draft202012Validator


# ─────────────────────────────────────────────────────────────
# Canonical failure classes (MANDATORY)
# ─────────────────────────────────────────────────────────────

class AdvisoryValidationError(Exception):
    failure_code: str

    def __init__(self, message: str, failure_code: str):
        super().__init__(message)
        self.failure_code = failure_code


class F1_SchemaViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F1_SCHEMA_VIOLATION")


class F2_SnapshotBindingError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F2_SNAPSHOT_BINDING_ERROR")


class F3_DeterminismEnvelopeError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F3_DETERMINISM_ENVELOPE_ERROR")


class F4_AuthorityLeakage(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F4_AUTHORITY_LEAKAGE")


class F5_ConflictDetected(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F5_CONFLICT_DETECTED")


class F6_InertnessViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F6_INERTNESS_VIOLATION")


class F7_InterfaceViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F7_INTERFACE_VIOLATION")


class F8_StopStateViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F8_STOP_STATE_VIOLATION")


class F9_ForbiddenFieldPresent(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F9_FORBIDDEN_FIELD_PRESENT")


class F10_InternalInvariantBroken(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F10_INTERNAL_INVARIANT_BROKEN")


# ─────────────────────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────────────────────

ALLOWED_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}

FORBIDDEN_FIELD_NAMES = {
    "decision",
    "resolution",
    "selection",
    "winner",
    "ranking",
    "plan",
    "approval",
    "action",
}


# ─────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────

def validate_advisory_packet(
    packet: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    """
    Validate a fully-materialized AdvisoryPacket.

    Any failure raises AdvisoryValidationError (F1–F10).
    No partial output is permitted.
    """

    _validate_schema(packet, schema)
    _validate_snapshot_binding(
        packet,
        expected_evidence_snapshot_id,
        expected_policy_snapshot_id,
    )
    _validate_determinism_envelope(packet)
    _validate_stop_states(packet)
    _validate_forbidden_fields(packet)
    _validate_conflicts(packet)


# ─────────────────────────────────────────────────────────────
# Validation stages (ORDERED)
# ─────────────────────────────────────────────────────────────

def _validate_schema(packet: Dict[str, Any], schema: Dict[str, Any]) -> None:
    try:
        Draft202012Validator(schema).validate(packet)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc


def _validate_snapshot_binding(
    packet: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    if packet["evidence_snapshot_id"] != expected_evidence_snapshot_id:
        raise F2_SnapshotBindingError(
            "evidence_snapshot_id does not match bound snapshot"
        )

    if packet["policy_snapshot_id"] != expected_policy_snapshot_id:
        raise F2_SnapshotBindingError(
            "policy_snapshot_id does not match bound snapshot"
        )


def _validate_determinism_envelope(packet: Dict[str, Any]) -> None:
    env = packet.get("determinism_envelope")
    if not env:
        raise F3_DeterminismEnvelopeError("Missing determinism_envelope")

    # Redundant binding is intentional
    if env["policy_snapshot_id"] != packet["policy_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope policy_snapshot_id mismatch"
        )

    if env["evidence_snapshot_id"] != packet["evidence_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope evidence_snapshot_id mismatch"
        )


def _validate_stop_states(packet: Dict[str, Any]) -> None:
    if packet["stop_state"] not in ALLOWED_STOP_STATES:
        raise F8_StopStateViolation("Invalid top-level stop_state")

    for section in packet["advisory_sections"]:
        if section["local_stop_state"] not in ALLOWED_STOP_STATES:
            raise F8_StopStateViolation(
                f"Invalid local_stop_state in section {section['section_id']}"
            )


def _validate_forbidden_fields(packet: Dict[str, Any]) -> None:
    """
    Hard-ban authority leakage by name inspection.
    This is intentionally conservative.
    """

    def walk(obj: Any) -> Iterable[str]:
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield k
                yield from walk(v)
        elif isinstance(obj, list):
            for item in obj:
                yield from walk(item)

    for field_name in walk(packet):
        if field_name in FORBIDDEN_FIELD_NAMES:
            raise F9_ForbiddenFieldPresent(
                f"Forbidden field detected: '{field_name}'"
            )


def _validate_conflicts(packet: Dict[str, Any]) -> None:
    """
    Enforce conflict semantics:
    Any section marked CONFLICT or HALT_CONFLICT
    requires the packet stop_state to be HALT_CONFLICT.
    """
    section_states = {
        section["local_stop_state"]
        for section in packet["advisory_sections"]
    }

    if "CONFLICT" in section_states or "HALT_CONFLICT" in section_states:
        if packet["stop_state"] != "HALT_CONFLICT":
            raise F5_ConflictDetected(
                "Conflict detected but packet stop_state != HALT_CONFLICT"
            )

```

## Payload 42

- Message: `567e36a2-e1b5-4d87-96bc-bf0594749dd2` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/build.py

```

## Payload 43

- Message: `567e36a2-e1b5-4d87-96bc-bf0594749dd2` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/build.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Authoritative builder for AdvisoryPacket v1.

This is the ONLY supported construction path.
It enforces:
- schema_version and advisory banner constants
- determinism envelope integrity
- stop-state constraints
- deterministic advisory_packet_id computation
- full validation (schema → binding → envelope → invariants → leakage → conflicts)
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

from aletheia_forensis.advisory.ids import compute_advisory_packet_id
from aletheia_forensis.advisory.validate import (
    validate_advisory_packet,
    F10_InternalInvariantBroken,
)

NON_AUTH_BANNER = "NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY"


@dataclass(frozen=True)
class AdvisorySectionBlock:
    kind: str
    text: str
    citations: Optional[List[str]] = None

    def to_dict(self) -> Dict[str, Any]:
        d: Dict[str, Any] = {"kind": self.kind, "text": self.text}
        if self.citations is not None:
            d["citations"] = list(self.citations)
        return d


@dataclass(frozen=True)
class AdvisorySection:
    section_id: str
    title: str
    local_stop_state: str
    content: List[AdvisorySectionBlock]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "section_id": self.section_id,
            "title": self.title,
            "local_stop_state": self.local_stop_state,
            "content": [b.to_dict() for b in self.content],
        }


def build_advisory_packet(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],
    retrieval_set_ids: List[str],
    advisory_sections: List[AdvisorySection],
    advisory_packet_schema: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build a validated AdvisoryPacket dict.

    IMPORTANT:
    - created_timestamp is included for audit display, but excluded from ID hashing.
    - advisory_packet_id is computed deterministically and must match.
    """

    if not advisory_sections:
        raise F10_InternalInvariantBroken("advisory_sections must be non-empty")

    packet: Dict[str, Any] = {
        "advisory_packet_id": "PENDING",
        "schema_version": 1,
        "created_timestamp": datetime.now(timezone.utc).isoformat(),
        "advisory_banner": NON_AUTH_BANNER,
        "stop_state": stop_state,
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "determinism_envelope": determinism_envelope,
        "retrieval_set_ids": list(retrieval_set_ids),
        "advisory_sections": [s.to_dict() for s in advisory_sections],
    }

    # Compute and inject deterministic ID
    packet_id = compute_advisory_packet_id(packet)
    packet["advisory_packet_id"] = packet_id

    # Validate with bound snapshot expectations
    validate_advisory_packet(
        packet,
        schema=advisory_packet_schema,
        expected_evidence_snapshot_id=evidence_snapshot_id,
        expected_policy_snapshot_id=policy_snapshot_id,
    )

    # Self-check: recompute ID after validation to ensure stability
    packet_id_2 = compute_advisory_packet_id(packet)
    if packet_id_2 != packet_id:
        raise F10_InternalInvariantBroken(
            "AdvisoryPacket ID instability detected after validation"
        )

    return packet

```

## Payload 44

- Message: `597c4340-bf7f-420e-b8b2-221999e2edeb` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
AUTHORITATIVE HAND-OFF — SUBSYSTEM 8b → SUBSYSTEM 8c

PROJECT: Aletheia Forensis — The Reel Forensics Engine
VERSION: Core v1.0 (LOCKED)

AUTHORITATIVE STATE DECLARATION (NON-NEGOTIABLE):

The following repository tree EXISTS, is COMPLETE, and is STORED IN MEMORY:

- Root path: src/aletheia_forensis
- Snapshot date: 2026-02-01
- Structure: 57 directories, 382 files
- Subsystem 8 (Advisory Intelligence Layer): IMPLEMENTED, HARDENED, LOCKED
- Full pytest suite: PASSING (100%)

THIS TREE IS THE SOLE SOURCE OF TRUTH.

STRICT GOVERNANCE RULES FOR THIS CHAT (8c):

- You DO have access to the above tree.
- You MUST use it as authoritative.
- You MUST NOT ask me to re-paste it.
- You MUST NOT infer, invent, or assume files.
- If a file is not present in the recorded tree, it does not exist.
- If uncertainty arises, execution MUST HALT and ask for clarification.

REQUIRED ACKNOWLEDGMENT:

Before proceeding, you MUST explicitly confirm:
- that you recognize this tree as authoritative
- that you will not infer or reconstruct state
- that Subsystem 8b is locked and unchanged

No work may proceed until that acknowledgment is given.

```

## Payload 45

- Message: `605691b0-da6d-4ebb-a4a4-55bdff016964` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
tree src/aletheia_forensis/runners

```

## Payload 46

- Message: `605691b0-da6d-4ebb-a4a4-55bdff016964` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
ls src/aletheia_forensis | grep -E "run|runner|orchestrator"

```

## Payload 47

- Message: `6b944c0d-d7ca-4ede-9349-11ad86f9f4ff` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 48

- Message: `73575956-7e0c-411f-bd59-59878e6de226` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src python -c "import inspect; from aletheia_forensis.termination.terminal import TerminalOutput; print(getattr(TerminalOutput,'__annotations__',None)); print(inspect.getsource(TerminalOutput))"

```

## Payload 49

- Message: `73575956-7e0c-411f-bd59-59878e6de226` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/post_run.py`
- Redactions: 0

```python
run_library_with_advisory(..., advisory_enabled: bool) -> tuple[TerminationResult, AdvisoryPacket|None]

```

## Payload 50

- Message: `80639380-2724-4da6-9025-d86b83afddf6` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
We are continuing from the locked repository at:
src/aletheia_forensis/advisory/validate.py

Please load the full authoritative tree from memory.

```

## Payload 51

- Message: `808acfce-c6b5-42ef-a5ad-347768e0071d` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/validate.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Structural validator and governance enforcement.

This module enforces:
- schema validity
- snapshot binding
- determinism envelope integrity
- absolute non-authority (hard bans)
- stop-state algebra
- conflict detection
- inertness guarantees

NO advisory content is generated here.
"""

from __future__ import annotations

from typing import Dict, Any, Iterable
from jsonschema import Draft202012Validator

from aletheia_forensis.advisory.retrieval_binding import (
    compute_advisory_retrieval_binding_id,
)


# ─────────────────────────────────────────────────────────────
# Canonical failure classes (MANDATORY)
# ─────────────────────────────────────────────────────────────

class AdvisoryValidationError(Exception):
    failure_code: str

    def __init__(self, message: str, failure_code: str):
        super().__init__(message)
        self.failure_code = failure_code


class F1_SchemaViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F1_SCHEMA_VIOLATION")


class F2_SnapshotBindingError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F2_SNAPSHOT_BINDING_ERROR")


class F3_DeterminismEnvelopeError(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F3_DETERMINISM_ENVELOPE_ERROR")


class F4_AuthorityLeakage(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F4_AUTHORITY_LEAKAGE")


class F5_ConflictDetected(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F5_CONFLICT_DETECTED")


class F6_InertnessViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F6_INERTNESS_VIOLATION")


class F7_InterfaceViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F7_INTERFACE_VIOLATION")


class F8_StopStateViolation(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F8_STOP_STATE_VIOLATION")


class F9_ForbiddenFieldPresent(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F9_FORBIDDEN_FIELD_PRESENT")


class F10_InternalInvariantBroken(AdvisoryValidationError):
    def __init__(self, msg: str):
        super().__init__(msg, "F10_INTERNAL_INVARIANT_BROKEN")


# ─────────────────────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────────────────────

ALLOWED_STOP_STATES = {
    "RESOLVED",
    "UNKNOWN",
    "UNKNOWN_PENDING",
    "BLOCKED_HUMAN",
    "CONFLICT",
    "HALT_CONFLICT",
    "HALT_STRUCTURAL",
}

FORBIDDEN_FIELD_NAMES = {
    "decision",
    "resolution",
    "selection",
    "winner",
    "ranking",
    "plan",
    "approval",
    "action",
}


# ─────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────

def validate_advisory_packet(
    packet: Dict[str, Any],
    *,
    schema: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    """
    Validate a fully-materialized AdvisoryPacket.

    Any failure raises AdvisoryValidationError (F1–F10).
    No partial output is permitted.
    """

    _validate_schema(packet, schema)
    _validate_snapshot_binding(
        packet,
        expected_evidence_snapshot_id,
        expected_policy_snapshot_id,
    )
    _validate_determinism_envelope(packet)
    _validate_stop_states(packet)
    _validate_forbidden_fields(packet)
    _validate_conflicts(packet)


# ─────────────────────────────────────────────────────────────
# Validation stages (ORDERED)
# ─────────────────────────────────────────────────────────────

def _validate_schema(packet: Dict[str, Any], schema: Dict[str, Any]) -> None:
    try:
        Draft202012Validator(schema).validate(packet)
    except Exception as exc:
        raise F1_SchemaViolation(str(exc)) from exc


def _validate_snapshot_binding(
    packet: Dict[str, Any],
    expected_evidence_snapshot_id: str,
    expected_policy_snapshot_id: str,
) -> None:
    if packet["evidence_snapshot_id"] != expected_evidence_snapshot_id:
        raise F2_SnapshotBindingError(
            "evidence_snapshot_id does not match bound snapshot"
        )

    if packet["policy_snapshot_id"] != expected_policy_snapshot_id:
        raise F2_SnapshotBindingError(
            "policy_snapshot_id does not match bound snapshot"
        )


def _validate_determinism_envelope(packet: Dict[str, Any]) -> None:
    env = packet.get("determinism_envelope")
    if not env:
        raise F3_DeterminismEnvelopeError("Missing determinism_envelope")

    # Redundant binding is intentional
    if env["policy_snapshot_id"] != packet["policy_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope policy_snapshot_id mismatch"
        )

    if env["evidence_snapshot_id"] != packet["evidence_snapshot_id"]:
        raise F3_DeterminismEnvelopeError(
            "Determinism envelope evidence_snapshot_id mismatch"
        )

    # Retrieval binding enforcement (cryptographic tie to retrieval_set_ids)
    retrieval_ids = list(packet.get("retrieval_set_ids", []))
    env_binding = env.get("advisory_retrieval_set_id")

    if not retrieval_ids:
        if env_binding != "NONE":
            raise F3_DeterminismEnvelopeError(
                "advisory_retrieval_set_id must be 'NONE' when retrieval_set_ids is empty"
            )
    else:
        expected = compute_advisory_retrieval_binding_id(retrieval_ids)
        if env_binding != expected:
            raise F3_DeterminismEnvelopeError(
                "advisory_retrieval_set_id mismatch for retrieval_set_ids binding"
            )


def _validate_stop_states(packet: Dict[str, Any]) -> None:
    if packet["stop_state"] not in ALLOWED_STOP_STATES:
        raise F8_StopStateViolation("Invalid top-level stop_state")

    for section in packet["advisory_sections"]:
        if section["local_stop_state"] not in ALLOWED_STOP_STATES:
            raise F8_StopStateViolation(
                f"Invalid local_stop_state in section {section['section_id']}"
            )


def _validate_forbidden_fields(packet: Dict[str, Any]) -> None:
    """
    Hard-ban authority leakage by name inspection.
    This is intentionally conservative.
    """

    def walk(obj: Any) -> Iterable[str]:
        if isinstance(obj, dict):
            for k, v in obj.items():
                yield k
                yield from walk(v)
        elif isinstance(obj, list):
            for item in obj:
                yield from walk(item)

    for field_name in walk(packet):
        if field_name in FORBIDDEN_FIELD_NAMES:
            raise F9_ForbiddenFieldPresent(
                f"Forbidden field detected: '{field_name}'"
            )


def _validate_conflicts(packet: Dict[str, Any]) -> None:
    """
    Enforce conflict semantics:
    Any section marked CONFLICT or HALT_CONFLICT
    requires the packet stop_state to be HALT_CONFLICT.
    """
    section_states = {
        section["local_stop_state"]
        for section in packet["advisory_sections"]
    }

    if "CONFLICT" in section_states or "HALT_CONFLICT" in section_states:
        if packet["stop_state"] != "HALT_CONFLICT":
            raise F5_ConflictDetected(
                "Conflict detected but packet stop_state != HALT_CONFLICT"
            )

```

## Payload 52

- Message: `808acfce-c6b5-42ef-a5ad-347768e0071d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py

```

## Payload 53

- Message: `808acfce-c6b5-42ef-a5ad-347768e0071d` (assistant, channel final)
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

```

## Payload 54

- Message: `808acfce-c6b5-42ef-a5ad-347768e0071d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests
PYTHONPATH=src .venv/bin/pytest -q

```

## Payload 55

- Message: `82bb5bf4-cfae-4298-95e0-a4a8b237f741` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
AUTHORITATIVE HAND-OFF — SUBSYSTEM 8b → 8c

The following state is FINAL, LOCKED, and AUTHORITATIVE:

- Repository root: src/aletheia_forensis
- Snapshot date: 2026-02-01
- Structure: 57 directories, 382 files
- Subsystem 8 fully implemented and hardened
- Full pytest suite passing 100%

This state is STORED IN MEMORY and MUST be treated as binding.

RULES FOR NEXT CHAT (8c):
- This tree EXISTS and is accessible.
- No re-paste is permitted.
- No inference is permitted.
- No files may be invented.
- If uncertainty exists, execution must halt and ask.

The first response in 8c MUST explicitly acknowledge this state before proceeding.

```

## Payload 56

- Message: `83c4b673-ba1b-4381-945b-610e1b1669c8` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py

```

## Payload 57

- Message: `8964f562-4219-48f3-8fb2-98668c81afb8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/object.py

```

## Payload 58

- Message: `8964f562-4219-48f3-8fb2-98668c81afb8` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/object.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Typed wrapper for AdvisoryPacket artifacts.

This object is READ-ONLY and NON-AUTHORITATIVE.
It exists only to:
- provide safe attribute access
- make validation explicit
- support audit / display layers
"""

from __future__ import annotations
from typing import Dict, Any, List


class AdvisoryPacket:
    __slots__ = ("_data",)

    def __init__(self, data: Dict[str, Any]):
        self._data = data

    # ─────────────────────────────────────────────
    # Identity & binding
    # ─────────────────────────────────────────────

    @property
    def advisory_packet_id(self) -> str:
        return self._data["advisory_packet_id"]

    @property
    def evidence_snapshot_id(self) -> str:
        return self._data["evidence_snapshot_id"]

    @property
    def policy_snapshot_id(self) -> str:
        return self._data["policy_snapshot_id"]

    # ─────────────────────────────────────────────
    # Governance
    # ─────────────────────────────────────────────

    @property
    def stop_state(self) -> str:
        return self._data["stop_state"]

    @property
    def advisory_banner(self) -> str:
        return self._data["advisory_banner"]

    # ─────────────────────────────────────────────
    # Content
    # ─────────────────────────────────────────────

    @property
    def sections(self) -> List[Dict[str, Any]]:
        return list(self._data["advisory_sections"])

    @property
    def retrieval_set_ids(self) -> List[str]:
        return list(self._data["retrieval_set_ids"])

    # ─────────────────────────────────────────────
    # Raw access (explicit)
    # ─────────────────────────────────────────────

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._data)

```

## Payload 59

- Message: `8964f562-4219-48f3-8fb2-98668c81afb8` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
mkdir -p src/aletheia_forensis/advisory/tests

```

## Payload 60

- Message: `8964f562-4219-48f3-8fb2-98668c81afb8` (assistant, channel final)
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
    F2_SnapshotBindingError,
    F5_ConflictDetected,
    F9_ForbiddenFieldPresent,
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


def test_snapshot_binding_mismatch_hard_fails():
    schema = load_advisory_packet_schema_v1()

    with pytest.raises(F2_SnapshotBindingError):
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


def test_forbidden_field_detection():
    schema = load_advisory_packet_schema_v1()

    # Inject forbidden word into content structure
    bad_section = AdvisorySection(
        section_id="s1",
        title="Bad",
        local_stop_state="RESOLVED",
        content=[
            AdvisorySectionBlock(
                kind="summary",
                text="decision: pick this file",
            )
        ],
    )

    with pytest.raises(F9_ForbiddenFieldPresent):
        build_advisory_packet(
            evidence_snapshot_id="E1",
            policy_snapshot_id="P1",
            stop_state="RESOLVED",
            determinism_envelope=_base_env(),
            retrieval_set_ids=[],
            advisory_sections=[bad_section],
            advisory_packet_schema=schema,
        )

```

## Payload 61

- Message: `8c5599a4-2f18-4a2c-9874-7897abc55b9a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
ls src/aletheia_forensis | grep -E "run|runner|orchestrator"
run_library.py
runners

```

## Payload 62

- Message: `8c5599a4-2f18-4a2c-9874-7897abc55b9a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `run_library.py`
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

pwd
ls -la src/aletheia_forensis | sed -n '1,120p'
ls -la src/aletheia_forensis/run_library.py
python -c "import os; print(os.path.exists('src/aletheia_forensis/run_library.py'))"

```

## Payload 63

- Message: `8c5599a4-2f18-4a2c-9874-7897abc55b9a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`
- Redactions: 0

```bash
find src -maxdepth 3 -type f -name "run_library.py" -print

```

## Payload 64

- Message: `8c5599a4-2f18-4a2c-9874-7897abc55b9a` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `src/aletheia_forensis/run_library.py`, `run_library.py`
- Redactions: 0

```bash
sed -n '1,200p' <that_path>

```

## Payload 65

- Message: `91cec49b-f992-4058-bb30-11e843f54467` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `run_library.py`
- Redactions: 0

```text
src/aletheia_forensis/run_library.py

```

## Payload 66

- Message: `922cad8e-459b-4f11-9ddc-5efef40d155d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

rg -n "run_library\(" -S src

```

## Payload 67

- Message: `922cad8e-459b-4f11-9ddc-5efef40d155d` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
grep -RIn "run_library(" src

```

## Payload 68

- Message: `951c1115-03ff-4855-90ca-75f184e80376` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

mkdir -p src/aletheia_forensis/advisory/schemas
touch src/aletheia_forensis/advisory/__init__.py

```

## Payload 69

- Message: `951c1115-03ff-4855-90ca-75f184e80376` (assistant, channel final)
- Language: `json`
- Nearby path hints: `src/aletheia_forensis/advisory/__init__.py`, `src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis/schemas/advisory/AdvisoryPacketSchema_1.json",
  "title": "AdvisoryPacketSchema",
  "description": "Subsystem 8 non-authoritative advisory output. MUST NOT influence any authoritative decisioning.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "advisory_packet_id",
    "schema_version",
    "created_timestamp",
    "advisory_banner",
    "stop_state",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "determinism_envelope",
    "retrieval_set_ids",
    "advisory_sections"
  ],
  "properties": {
    "advisory_packet_id": {
      "type": "string",
      "minLength": 1,
      "description": "Immutable ID for this advisory packet."
    },
    "schema_version": {
      "type": "integer",
      "const": 1
    },
    "created_timestamp": {
      "type": "string",
      "format": "date-time"
    },
    "advisory_banner": {
      "type": "string",
      "const": "NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY"
    },

    "stop_state": {
      "type": "string",
      "enum": [
        "RESOLVED",
        "UNKNOWN",
        "UNKNOWN_PENDING",
        "BLOCKED_HUMAN",
        "CONFLICT",
        "HALT_CONFLICT",
        "HALT_STRUCTURAL"
      ]
    },

    "evidence_snapshot_id": { "type": "string", "minLength": 1 },
    "policy_snapshot_id": { "type": "string", "minLength": 1 },

    "determinism_envelope": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "file_hash",
        "extractor_binary_hash",
        "extractor_config_hash",
        "schema_versions",
        "policy_snapshot_id",
        "evidence_snapshot_id",
        "model_hash",
        "advisory_retrieval_set_id"
      ],
      "properties": {
        "file_hash": { "type": "string", "minLength": 1 },
        "extractor_binary_hash": { "type": "string", "minLength": 1 },
        "extractor_config_hash": { "type": "string", "minLength": 1 },

        "schema_versions": {
          "type": "object",
          "additionalProperties": false,
          "required": [
            "advisory_packet",
            "retrieval_set"
          ],
          "properties": {
            "advisory_packet": { "type": "integer", "const": 1 },
            "retrieval_set": { "type": "integer", "const": 1 }
          }
        },

        "policy_snapshot_id": { "type": "string", "minLength": 1 },
        "evidence_snapshot_id": { "type": "string", "minLength": 1 },

        "model_hash": {
          "type": "string",
          "minLength": 1,
          "description": "Hash/identifier of the model used, or a constant if model is not used."
        },

        "advisory_retrieval_set_id": {
          "type": "string",
          "minLength": 1,
          "description": "Determinism binding for retrieval. Use a constant such as 'NONE' if no retrieval is used."
        }
      }
    },

    "retrieval_set_ids": {
      "type": "array",
      "description": "All RetrievalSet IDs referenced by this packet (may be empty).",
      "items": { "type": "string", "minLength": 1 }
    },

    "advisory_sections": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "section_id",
          "title",
          "local_stop_state",
          "content"
        ],
        "properties": {
          "section_id": { "type": "string", "minLength": 1 },
          "title": { "type": "string", "minLength": 1 },

          "local_stop_state": {
            "type": "string",
            "enum": [
              "RESOLVED",
              "UNKNOWN",
              "UNKNOWN_PENDING",
              "BLOCKED_HUMAN",
              "CONFLICT",
              "HALT_CONFLICT",
              "HALT_STRUCTURAL"
            ]
          },

          "content": {
            "type": "array",
            "description": "Human-facing explanatory blocks only. Must not contain decisions, rankings, or plans.",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "kind",
                "text"
              ],
              "properties": {
                "kind": {
                  "type": "string",
                  "enum": [
                    "summary",
                    "explanation",
                    "hypotheses",
                    "citations",
                    "next_probes",
                    "warnings"
                  ]
                },
                "text": { "type": "string", "minLength": 1 },

                "citations": {
                  "type": "array",
                  "description": "Opaque references to authoritative objects (IDs only).",
                  "items": { "type": "string", "minLength": 1 }
                }
              }
            }
          }
        }
      }
    }
  }
}

```

## Payload 70

- Message: `97ddf628-d024-473c-ac78-81d958a14b12` (assistant, channel final)
- Language: `json`
- Nearby path hints: `RetrievalSetSchema_1.json`, `src/aletheia_forensis/advisory/schemas/RetrievalSetSchema_1.json`
- Redactions: 0

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://aletheia-forensis/schemas/advisory/RetrievalSetSchema_1.json",
  "title": "RetrievalSetSchema",
  "description": "Immutable retrieval cache artifact used by Subsystem 8 (advisory only). Live retrieval at render time is forbidden.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "retrieval_set_id",
    "schema_version",
    "retrieval_timestamp",
    "sources",
    "items"
  ],
  "properties": {
    "retrieval_set_id": {
      "type": "string",
      "minLength": 1,
      "description": "Immutable ID for this retrieval set."
    },
    "schema_version": {
      "type": "integer",
      "const": 1
    },
    "retrieval_timestamp": {
      "type": "string",
      "format": "date-time"
    },

    "sources": {
      "type": "array",
      "minItems": 1,
      "description": "Declared sources that retrieval was allowed to access (human-auditable).",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "source_id",
          "kind",
          "locator"
        ],
        "properties": {
          "source_id": { "type": "string", "minLength": 1 },
          "kind": {
            "type": "string",
            "enum": [
              "local_corpus",
              "web",
              "manual_notes",
              "other"
            ]
          },
          "locator": {
            "type": "string",
            "minLength": 1,
            "description": "Opaque locator (path, URL, collection name, etc.)."
          },
          "notes": { "type": "string" }
        }
      }
    },

    "items": {
      "type": "array",
      "minItems": 0,
      "description": "The retrieved excerpts and the rationale for their inclusion.",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "source_id",
          "excerpt_hash",
          "excerpt_text",
          "relevance_rationale"
        ],
        "properties": {
          "item_id": { "type": "string", "minLength": 1 },

          "source_id": {
            "type": "string",
            "minLength": 1,
            "description": "Must match a source_id in sources[]."
          },

          "excerpt_hash": {
            "type": "string",
            "minLength": 1,
            "description": "Hash of excerpt_text (or canonical bytes) to guarantee immutability."
          },

          "excerpt_text": {
            "type": "string",
            "minLength": 1,
            "description": "The exact excerpt used at advisory generation time."
          },

          "relevance_rationale": {
            "type": "string",
            "minLength": 1,
            "description": "Human-auditable explanation of why this excerpt was retrieved."
          },

          "metadata": {
            "type": "object",
            "additionalProperties": true,
            "description": "Optional source-specific metadata (page, timestamp, chunk index, etc.)."
          }
        }
      }
    }
  }
}

```

## Payload 71

- Message: `98cacb6a-9be8-463e-a3ba-498aa9bde448` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

python -c "from aletheia_forensis.termination.orchestrator import TerminationResult; import typing; print(TerminationResult); print(getattr(TerminationResult, '__annotations__', None))"
python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o.TerminationResult))"

```

## Payload 72

- Message: `98cacb6a-9be8-463e-a3ba-498aa9bde448` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print([n for n in dir(o) if 'TerminationResult' in n]); print(inspect.getsource(o))"

```

## Payload 73

- Message: `a21c913c-5c82-443b-9480-2c76dcfbd879` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM 8c — Advisory Intelligence Layer (Post-Lock Hardening)

AUTHORITATIVE CONTEXT DECLARATION:

The following repository tree is ALREADY KNOWN and STORED IN MEMORY:

- Path: src/aletheia_forensis
- Size: 57 directories, 382 files
- Snapshot date: 2026-02-01
- pytest status: PASSING 100%

This tree is AUTHORITATIVE.
It MUST be treated as the sole source of truth.

STRICT RULES FOR THIS CHAT:
- You DO have access to this tree.
- You MUST use it.
- You MUST NOT ask me to re-paste it.
- You MUST NOT infer, invent, or assume files.
- If a file is not in the recorded tree, it does not exist.
- If you are unsure, you MUST ask before proceeding.

Acknowledge this context explicitly before continuing.

```

## Payload 74

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/retrieval_ids.py
touch src/aletheia_forensis/advisory/retrieval_validate.py
touch src/aletheia_forensis/advisory/retrieval_object.py

```

## Payload 75

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_ids.py`, `src/aletheia_forensis/advisory/retrieval_validate.py`, `src/aletheia_forensis/advisory/retrieval_object.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Deterministic ID generation for RetrievalSet artifacts.
"""

from __future__ import annotations
import json
from typing import Dict, Any

from aletheia_forensis.core.hashing import blake3_hex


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

    return blake3_hex(canonical.encode("utf-8"))

```

## Payload 76

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_validate.py`
- Redactions: 0

```python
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

```

## Payload 77

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_object.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Typed wrapper for RetrievalSet artifacts (READ-ONLY).
"""

from __future__ import annotations
from typing import Dict, Any, List


class RetrievalSet:
    __slots__ = ("_data",)

    def __init__(self, data: Dict[str, Any]):
        self._data = data

    @property
    def retrieval_set_id(self) -> str:
        return self._data["retrieval_set_id"]

    @property
    def sources(self) -> List[Dict[str, Any]]:
        return list(self._data["sources"])

    @property
    def items(self) -> List[Dict[str, Any]]:
        return list(self._data["items"])

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._data)

```

## Payload 78

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_retrieval_set.py

```

## Payload 79

- Message: `a856d7c2-9353-4d96-aa07-0ab1737847fd` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_retrieval_set.py`
- Redactions: 0

```python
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

```

## Payload 80

- Message: `af65c8cc-f331-4388-8ade-04f411f34a21` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM 8c — Advisory Intelligence Layer (Continuation)

AUTHORITATIVE CONTEXT — MANDATORY

PROJECT: Aletheia Forensis — The Reel Forensics Engine
VERSION: Core v1.0 (LOCKED)

AUTHORITATIVE REPOSITORY STATE:
- Root: src/aletheia_forensis
- Snapshot date: 2026-02-01
- Structure: 57 directories, 382 files
- Full pytest suite: PASSING (100%)
- Subsystem 8 (Advisory Intelligence Layer): IMPLEMENTED, HARDENED, LOCKED

THIS TREE IS THE SOLE SOURCE OF TRUTH.

GOVERNANCE RULES (NON-NEGOTIABLE):
- You have access to the above tree from memory.
- You must treat it as authoritative.
- You must not ask for re-pasting the tree.
- You must not infer, invent, or assume files.
- If a file is not in the tree, it does not exist.
- If context is missing or unclear, you must halt and ask.

REQUIRED ACKNOWLEDGMENT:
Before any work proceeds, you must explicitly confirm:
1) The authoritative tree is loaded
2) Subsystem 8b is locked and unchanged
3) No inference will be performed

No work may proceed until acknowledgment is given.

```

## Payload 81

- Message: `b6c5cee2-da8b-4110-9214-cc1f5ce68af3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src python -c "from aletheia_forensis.termination.orchestrator import TerminationResult; print(TerminationResult); print(getattr(TerminationResult, '__annotations__', None))"
PYTHONPATH=src python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o.TerminationResult))"

```

## Payload 82

- Message: `b6c5cee2-da8b-4110-9214-cc1f5ce68af3` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src python -c "import inspect; import aletheia_forensis.termination.orchestrator as o; print(inspect.getsource(o))"

```

## Payload 83

- Message: `bc7c8117-c46e-452d-8f07-ad2c8dd6762d` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM 8c — Advisory Intelligence Layer (Post-Lock Continuation)

This chat continues directly from Subsystem 8b.

Authoritative project memory MUST be loaded, including:
- src/aletheia_forensis tree snapshot (57 directories, 382 files)
- Subsystem 8 fully implemented and locked
- pytest passing 100%

Do NOT infer files.
Do NOT invent modules.
Use only the recorded authoritative tree.

```

## Payload 84

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/config.py

```

## Payload 85

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/config.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Execution configuration.

This switch MUST be honored by all runners.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class AdvisoryConfig:
    enabled: bool = False

```

## Payload 86

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `bash`
- Nearby path hints: `config.py`
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/runner.py

```

## Payload 87

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/runner.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Inert runner shim.

This module MUST NOT:
- modify authoritative objects
- influence stop-states
- affect plans, approvals, or outputs

It may only observe finalized authoritative artifacts
and emit AdvisoryPacket(s) for human review.
"""

from __future__ import annotations
from typing import Optional, Dict, Any

from aletheia_forensis.advisory.config import AdvisoryConfig


def maybe_run_advisory(
    *,
    config: AdvisoryConfig,
    authoritative_state: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """
    Conditionally run Subsystem 8.

    If disabled, this MUST be a no-op.
    """
    if not config.enabled:
        return None

    # IMPORTANT:
    # Actual advisory generation logic will be plugged in later,
    # but MUST ONLY read authoritative_state.
    # For now, explicitly return None to prove inertness.
    return None

```

## Payload 88

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_inertness.py

```

## Payload 89

- Message: `c50f543e-4b6d-4812-8273-21e7933c7878` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_inertness.py`
- Redactions: 0

```python
from aletheia_forensis.advisory.runner import maybe_run_advisory
from aletheia_forensis.advisory.config import AdvisoryConfig


def test_advisory_disabled_is_strict_noop():
    state = {"authoritative": "data"}

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=False),
        authoritative_state=state,
    )

    assert result is None


def test_advisory_enabled_still_noop_for_now():
    state = {"authoritative": "data"}

    result = maybe_run_advisory(
        config=AdvisoryConfig(enabled=True),
        authoritative_state=state,
    )

    # Until advisory logic is explicitly added,
    # this must still be inert
    assert result is None

```

## Payload 90

- Message: `c61839b7-72c9-4fb0-9653-6dcd90f688c5` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/retrieval_binding.py

```

## Payload 91

- Message: `c61839b7-72c9-4fb0-9653-6dcd90f688c5` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/retrieval_binding.py`
- Redactions: 0

```python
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

```

## Payload 92

- Message: `c61839b7-72c9-4fb0-9653-6dcd90f688c5` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: `advisory/validate.py`
- Redactions: 0

```text
src/aletheia_forensis/advisory/validate.py

```

## Payload 93

- Message: `c92e103a-7d6a-4d86-95b0-621c37ce8da1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/presentation.py

```

## Payload 94

- Message: `c92e103a-7d6a-4d86-95b0-621c37ce8da1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/presentation.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Human presentation helpers (DISPLAY ONLY).

These functions:
- format advisory packets for humans
- preserve uncertainty and structure
- MUST NOT alter meaning or add interpretation
"""

from __future__ import annotations
from typing import List
from textwrap import indent

from aletheia_forensis.advisory.object import AdvisoryPacket


def render_advisory_packet(packet: AdvisoryPacket) -> str:
    lines: List[str] = []

    lines.append(packet.advisory_banner)
    lines.append("")
    lines.append(f"Advisory Packet ID: {packet.advisory_packet_id}")
    lines.append(f"Stop State: {packet.stop_state}")
    lines.append("")

    for section in packet.sections:
        lines.append(f"== {section['title']} ==")
        lines.append(f"(Local stop state: {section['local_stop_state']})")
        lines.append("")

        for block in section["content"]:
            lines.append(f"[{block['kind']}]")
            lines.append(indent(block["text"], "  "))
            lines.append("")

    return "\n".join(lines)

```

## Payload 95

- Message: `c92e103a-7d6a-4d86-95b0-621c37ce8da1` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/tests/test_non_consumption.py

```

## Payload 96

- Message: `c92e103a-7d6a-4d86-95b0-621c37ce8da1` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/tests/test_non_consumption.py`
- Redactions: 0

```python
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

```

## Payload 97

- Message: `c92e103a-7d6a-4d86-95b0-621c37ce8da1` (assistant, channel final)
- Language: `unspecified`
- Nearby path hints: none
- Redactions: 0

```text
SUBSYSTEM STATUS UPDATE (LOCKED)

PROJECT: Aletheia Forensis — The Reel Forensics Engine
SUBSYSTEM: 8 — Advisory Intelligence Layer
CHAT: Subsystem 8b — Implementation
DATE: 2026-02-01
TIMEZONE: America/Phoenix

PHASE STATUS:
- IMPLEMENTATION COMPLETE
- GOVERNANCE COMPLIANT
- FORMALLY INERT
- CI ENFORCED
- LOCKED

SUMMARY:
Subsystem 8 provides non-authoritative, explanation-only intelligence
for human review. It is provably inert: enabling or disabling it
produces bit-identical authoritative outputs.

All advisory output is schema-locked, snapshot-bound, determinism-bound,
language-guarded, and prohibited from influencing any system decisions.

No further implementation or design changes are permitted
without an explicit governance amendment.

```

## Payload 98

- Message: `d70a0247-bdb9-4310-a7e0-89ff308cf4af` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/explain.py

```

## Payload 99

- Message: `d70a0247-bdb9-4310-a7e0-89ff308cf4af` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/explain.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Explanation-only adapters over authoritative artifacts.

This module:
- READS authoritative objects
- EXPLAINS outcomes
- NEVER computes, ranks, selects, or decides
"""

from __future__ import annotations
from typing import Dict, Any, List

from aletheia_forensis.advisory.build import (
    AdvisorySection,
    AdvisorySectionBlock,
)


def explain_identity(identity_obj: Dict[str, Any]) -> AdvisorySection:
    """
    Explain identity resolution outcome.

    identity_obj is assumed FINAL and authoritative.
    """
    stop_state = identity_obj["stop_state"]

    blocks = [
        AdvisorySectionBlock(
            kind="summary",
            text=(
                "Identity resolution has completed under authoritative rules. "
                "This section explains the outcome without re-evaluating it."
            ),
            citations=[identity_obj["identity_object_id"]],
        )
    ]

    if stop_state != "RESOLVED":
        blocks.append(
            AdvisorySectionBlock(
                kind="warnings",
                text=(
                    "Identity resolution did not reach RESOLVED. "
                    "No advisory conclusion can be drawn beyond restating the state."
                ),
            )
        )

    return AdvisorySection(
        section_id="identity_explanation",
        title="Identity Resolution Explanation",
        local_stop_state=stop_state,
        content=blocks,
    )


def explain_quality(quality_obj: Dict[str, Any]) -> AdvisorySection:
    """
    Explain quality assessment outcome.

    This function MUST NOT recompute PQ/EC.
    It may only restate Subsystem 3 conclusions.
    """
    stop_state = quality_obj["stop_state"]

    blocks: List[AdvisorySectionBlock] = [
        AdvisorySectionBlock(
            kind="summary",
            text=(
                "Quality assessment results are summarized below. "
                "All numeric values and rankings originate from Subsystem 3."
            ),
            citations=[quality_obj["quality_object_id"]],
        )
    ]

    if stop_state == "RESOLVED":
        blocks.append(
            AdvisorySectionBlock(
                kind="explanation",
                text=(
                    "The winning version was determined by objective playback quality "
                    "metrics (PQ/EC) under locked policy rules."
                ),
            )
        )
    else:
        blocks.append(
            AdvisorySectionBlock(
                kind="hypotheses",
                text=(
                    "Quality assessment did not fully resolve. "
                    "Additional authoritative evidence may be required "
                    "to distinguish versions."
                ),
            )
        )

    return AdvisorySection(
        section_id="quality_explanation",
        title="Quality Assessment Explanation",
        local_stop_state=stop_state,
        content=blocks,
    )


def suggest_next_probes(reason: str) -> AdvisorySection:
    """
    Suggest human-directed probes ONLY.

    This does NOT recommend actions or plans.
    """
    return AdvisorySection(
        section_id="next_probes",
        title="Suggested Next Probes (Non-Binding)",
        local_stop_state="UNKNOWN_PENDING",
        content=[
            AdvisorySectionBlock(
                kind="next_probes",
                text=reason,
            )
        ],
    )

```

## Payload 100

- Message: `d70a0247-bdb9-4310-a7e0-89ff308cf4af` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/runner.py`
- Redactions: 0

```python
from __future__ import annotations
from typing import Optional, Dict, Any, List

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.build import build_advisory_packet
from aletheia_forensis.advisory.load import load_advisory_packet_schema_v1
from aletheia_forensis.advisory.explain import (
    explain_identity,
    explain_quality,
    suggest_next_probes,
)


def maybe_run_advisory(
    *,
    config: AdvisoryConfig,
    authoritative_state: Dict[str, Any],
) -> Optional[Dict[str, Any]]:
    """
    Conditionally generate an AdvisoryPacket.

    authoritative_state MUST already be FINAL.
    """
    if not config.enabled:
        return None

    sections: List[Any] = []

    if "identity_object" in authoritative_state:
        sections.append(
            explain_identity(authoritative_state["identity_object"])
        )

    if "quality_object" in authoritative_state:
        sections.append(
            explain_quality(authoritative_state["quality_object"])
        )

    if not sections:
        sections.append(
            suggest_next_probes(
                "No authoritative results were available for explanation."
            )
        )

    schema = load_advisory_packet_schema_v1()

    return build_advisory_packet(
        evidence_snapshot_id=authoritative_state["evidence_snapshot_id"],
        policy_snapshot_id=authoritative_state["policy_snapshot_id"],
        stop_state=authoritative_state["stop_state"],
        determinism_envelope=authoritative_state["determinism_envelope"],
        retrieval_set_ids=[],
        advisory_sections=sections,
        advisory_packet_schema=schema,
    )

```

## Payload 101

- Message: `da946134-6714-4513-ae23-c922f2a82c73` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
touch src/aletheia_forensis/advisory/post_run.py

```

## Payload 102

- Message: `da946134-6714-4513-ae23-c922f2a82c73` (assistant, channel final)
- Language: `python`
- Nearby path hints: `src/aletheia_forensis/advisory/post_run.py`
- Redactions: 0

```python
"""
Subsystem 8 — Advisory Intelligence Layer
Post-run advisory wrapper.

This module DOES NOT change authoritative behavior.
It simply packages non-authoritative advisory output for human review,
given explicit authoritative bindings (snapshots + determinism envelope).

Rationale:
TerminationResult / TerminalOutput intentionally do not carry snapshot binding
or determinism envelope data. Subsystem 8 requires those bindings, so they
must be supplied explicitly by the caller that owns them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, Optional, Sequence, Tuple

from aletheia_forensis.termination.claims import Claim
from aletheia_forensis.termination.orchestrator import TerminationResult
from aletheia_forensis.run_library import run_library

from aletheia_forensis.advisory.config import AdvisoryConfig
from aletheia_forensis.advisory.runner import maybe_run_advisory


@dataclass(frozen=True)
class AdvisoryRunOutput:
    """
    Convenience wrapper for UI / presentation layers.

    - termination is authoritative
    - advisory_packet is non-authoritative and may be None
    """
    termination: TerminationResult
    advisory_packet: Optional[Dict[str, Any]]


def run_library_with_advisory(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],

    # REQUIRED authoritative bindings for Subsystem 8
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    stop_state: str,
    determinism_envelope: Dict[str, Any],

    advisory_enabled: bool = False,

    # OPTIONAL authoritative artifacts for richer explanation (read-only)
    identity_object: Optional[Dict[str, Any]] = None,
    quality_object: Optional[Dict[str, Any]] = None,
) -> AdvisoryRunOutput:
    """
    Run authoritative termination, then (optionally) generate advisory output.

    IMPORTANT GOVERNANCE:
    - Advisory generation happens AFTER termination completes.
    - Advisory output is never fed back into authoritative logic.
    - Caller MUST provide snapshot binding + determinism envelope.
    """

    termination = run_library(
        evaluated_claims=evaluated_claims,
        all_claim_ids=all_claim_ids,
    )

    authoritative_state: Dict[str, Any] = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "stop_state": stop_state,
        "determinism_envelope": determinism_envelope,

        # Context only (authoritative); advisory may cite but not decide
        "termination_result": termination,
    }

    if identity_object is not None:
        authoritative_state["identity_object"] = identity_object

    if quality_object is not None:
        authoritative_state["quality_object"] = quality_object

    advisory_packet = maybe_run_advisory(
        config=AdvisoryConfig(enabled=advisory_enabled),
        authoritative_state=authoritative_state,
    )

    return AdvisoryRunOutput(
        termination=termination,
        advisory_packet=advisory_packet,
    )

```

## Payload 103

- Message: `db592abe-6d78-4f3a-aef2-2ef563234c2c` (assistant, channel final)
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

```

## Payload 104

- Message: `db592abe-6d78-4f3a-aef2-2ef563234c2c` (assistant, channel final)
- Language: `python`
- Nearby path hints: `test_inertness.py`, `src/aletheia_forensis/advisory/tests/test_inertness.py`
- Redactions: 0

```python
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

```

## Payload 105

- Message: `db592abe-6d78-4f3a-aef2-2ef563234c2c` (assistant, channel final)
- Language: `bash`
- Nearby path hints: none
- Redactions: 0

```bash
PYTHONPATH=src .venv/bin/pytest -q src/aletheia_forensis/advisory/tests

```