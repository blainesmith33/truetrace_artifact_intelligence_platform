# Actual sharded EvidenceObjects and handoff

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9i. AI Operator _ Library Doctor_698bbd17-9fe0-8328-9a1c-8c1ccb6c8924.raw.json` (blob `17d340c1ffafed6b17bfe215d24f9b1241fdaa5d`); Markdown blob `7ffea1f3fd3c8173d45a06c4be4340eccc2d2922`. Historical evidence only, not new authorization or runtime certification.

## Source user message `ad0ed35e-55a2-4825-bb60-5c00a4f63ade`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
echo "=== schema_version counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .schema_version // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== object_type counts for this evidence_snapshot_id ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .object_type // "NULL"
' evidence_store/objects/blake3/*.json | sort | uniq -c && \
echo && \
echo "=== show ONE matching object (first 80 lines) ===" && \
jq -r '
  select(.evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
' evidence_store/objects/blake3/*.json | head -n 80
=== schema_version counts for this evidence_snapshot_id ===
     12 QualityObjectSchema:1

=== object_type counts for this evidence_snapshot_id ===
     12 NULL

=== show ONE matching object (first 80 lines) ===
{
  "comparison_outcome": null,
  "determinism_envelope": {
    "advisory_retrieval_set_id": null,
    "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
    "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
    "file_hash": "blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f",
    "model_hash": null,
    "policy_snapshot_id": "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9",
    "schema_version": "QualityObjectSchema:1"
  },
  "ec": 0.39999999999999997,
  "evidence_ids": [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"
  ],
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9",
  "pq": "UNKNOWN",
  "quality_object_id": "blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa",
  "safety_disposition": "REQUIRES_ESCALATION",
  "schema_version": "QualityObjectSchema:1"
}
{
  "comparison_outcome": null,
  "determinism_envelope": {
    "advisory_retrieval_set_id": null,
    "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
    "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
    "file_hash": "blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59",
    "model_hash": null,
    "policy_snapshot_id": "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9",
    "schema_version": "QualityObjectSchema:1"
  },
  "ec": 0.4,
  "ec_penalties_applied": [
    {
      "code": "missing_primary_video_stream",
      "weight": "0.40"
    },
    {
      "code": "missing_primary_audio_stream",
      "weight": "0.20"
    }
  ],
  "ec_reasons": [
    "penalty_applied:missing_primary_video_stream",
    "penalty_applied:missing_primary_audio_stream"
  ],
  "evidence_ids": [
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9"
  ],
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:7b9515cd50f4b10ccbf9bbf2c69df7513df850ff056bedad2755fd18701b78c9",
  "pq": "UNKNOWN",
  "quality_object_id": "blake3:0db5536029bdf7976f4a1a9ca998d5f9c06b80b36f6c221f4640e886ede39385",
  "safety_disposition": "REQUIRES_ESCALATION",
  "schema_version": "QualityObjectSchema:1"
}
{
  "comparison_outcome": null,
  "determinism_envelope": {
    "advisory_retrieval_set_id": null,
    "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
    "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
    "file_hash": "blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f",
    "model_hash": null,
    "policy_snapshot_id": "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34",
    "schema_version": "QualityObjectSchema:1"
  },
  "ec": 1.0,
  "evidence_ids": [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"
  ],
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34",
  "pq": "UNKNOWN",
  "quality_object_id": "blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b",
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel import duplicate_object
print("build_duplicate_object signature:")
print(inspect.signature(duplicate_object.build_duplicate_object))
print("\n---\nDocstring (first ~40 lines):")
doc = (duplicate_object.build_duplicate_object.__doc__ or "").strip().splitlines()
for line in doc[:40]:
    print(line)
PY
build_duplicate_object signature:
(*, policy_snapshot_id: 'str', evidence_snapshot_id: 'str', toolchain_manifest_id: 'str', file_a_id: 'str', file_b_id: 'str', tier: 'str', file_hash_a: 'Optional[str]' = None, file_hash_b: 'Optional[str]' = None, video_stream_hash_a: 'Optional[str]' = None, video_stream_hash_b: 'Optional[str]' = None, audio_stream_hash_a: 'Optional[str]' = None, audio_stream_hash_b: 'Optional[str]' = None, tier3: 'Optional[Tier3Inputs]' = None, identity_stop_state_a: 'str' = 'UNKNOWN', identity_stop_state_b: 'str' = 'UNKNOWN', identity_object_id: 'Optional[str]' = None, cut_descriptor_id: 'Optional[str]' = None, policy_lineage_compatible: 'bool' = True, evidence_ids: 'Optional[Sequence[str]]' = None) -> 'Dict[str, Any]'

---
Docstring (first ~40 lines):
Deterministically build a DuplicateObject artifact.

This builder:
  - consumes authoritative-derived signals from upstream subsystems
  - enforces the locked Tier 1/2/3 requirement logic
  - outputs a schema-valid DuplicateObjectSchema:1 payload
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `58fa774d-43e5-488b-9c81-0943a171b87c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
cat > src/aletheia_forensis/runners/dupe_mislabel_snapshot.py <<'PY'
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence

from aletheia_forensis.dupe_mislabel.duplicate_object import (
    TIER_1,
    build_duplicate_object,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    ACTION_MARK_REDUNDANT,
    PlanItemInput,
    build_correction_plan,
)

DUMMY_ZERO_FILE_ID = "blake3:" + ("0" * 64)


def _is_probable_evidence_object(obj: Dict[str, Any]) -> bool:
    # We cannot rely on object_type (your objects have it NULL / absent).
    # So: EvidenceObjects reliably contain an evidence_object_id AND a file_hash (or file_id).
    if not isinstance(obj, dict):
        return False
    if "evidence_object_id" not in obj:
        return False
    if "evidence_snapshot_id" not in obj:
        return False
    if ("file_hash" not in obj) and ("file_id" not in obj):
        return False
    return True


def _file_id_from_evidence_obj(obj: Dict[str, Any]) -> str:
    # Locked convention elsewhere: file_id == file_hash (blake3:...)
    if "file_hash" in obj and isinstance(obj["file_hash"], str):
        return obj["file_hash"]
    if "file_id" in obj and isinstance(obj["file_id"], str):
        return obj["file_id"]
    raise KeyError("EvidenceObject missing file_hash/file_id")


def _load_objects(objects_root: Path) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for p in objects_root.glob("*.json"):
        try:
            out.append(json.loads(p.read_text("utf-8")))
        except Exception:
            # Ignore corrupt/non-json entries
            continue
    return out


def _build_noop_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
) -> Dict[str, Any]:
PY  raise SystemExit(main())ndent=2))RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION", d in duplicate_objects if d.get("file_a_i
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe \
  > /tmp/correction_plan_real.json && \
jq -r '.plan_id, (.plan_items|length|tostring)' /tmp/correction_plan_real.json
blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f
1
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src .venv/bin/python - <<'PY'
import json
from pathlib import Path
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_store_root = repo_root / "evidence_store"
plan = json.loads(Path("/tmp/correction_plan_real.json").read_text(encoding="utf-8"))

out = persist_correction_plan_snapshot(
    evidence_store_root=evidence_store_root,
    correction_plan=plan,
)
print(out)
PY
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PLAN_ID="$(jq -r '.plan_id' /tmp/correction_plan_real.json)" && \
PYTHONPATH=src .venv/bin/python \
  -m aletheia_forensis.runners.correction_dry_run \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --plan-id "$PLAN_ID"
/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e2c0ca39-7a75-477f-a757-09b163e64d8d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
jq -r '
  [
    "REPORT_ID=" + .artifact_id,
    "SCHEMA_VERSION=" + .schema_version,
    "PLAN_ID=" + .inputs.plan_ids[0],
    "EVIDENCE_SNAPSHOT_ID=" + .evidence_snapshot_id,
    "POLICY_SNAPSHOT_ID=" + .policy_snapshot_id,
    "TOOLCHAIN_MANIFEST_ID=" + .toolchain_manifest_id,
    "APPROVAL_REQUEST_ALLOWED=" + (.approval_request_allowed|tostring),
    "STOP_STATE=" + .stop_state,
    "",
    "would_happen:",
    (.would_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" targets="+(.value.target_ids|join(","))+" reversible="+(.value.reversible|tostring)+" notes="+(.value.notes//"")) | join("\n")),
    "",
    "would_not_happen:",
    (.would_not_happen | map("  - "+.) | join("\n")),
    "",
    "cannot_happen:",
    (.cannot_happen | to_entries | map("  - ["+(.key|tostring)+"] action="+.value.action+" reason="+.value.reason+" blocked_by="+(.value.blocked_by_object_ids|join(","))) | join("\n"))
  ] | .[]
' evidence_store/reports/correction_dry_run/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
REPORT_ID=blake3:66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94
SCHEMA_VERSION=SafetyDryRunReportSchema:1
PLAN_ID=blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f
EVIDENCE_SNAPSHOT_ID=blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
POLICY_SNAPSHOT_ID=blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
TOOLCHAIN_MANIFEST_ID=blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe
APPROVAL_REQUEST_ALLOWED=false
STOP_STATE=RESOLVED

would_happen:
  - [0] action=MARK_REDUNDANT targets=blake3:0000000000000000000000000000000000000000000000000000000000000000 reversible=true notes=DRY_RUN_ONLY

would_not_happen:
  - NO_FILES_MODIFIED_DRY_RUN_ONLY

cannot_happen:

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5041c7ec-bf98-4b9b-904f-13c2ebfacb19`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
SNAP="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id==$snap)
  | .evidence_ids[0] // empty
  ' --arg snap "$SNAP" evidence_store/objects/blake3/*.json | head -n 1)" && \
echo "EVIDENCE_ID=$EID" && \
echo "=== matching object file(s) containing that id ===" && \
grep -RIl "\"$EID\"" evidence_store/objects/blake3 || true
EVIDENCE_ID=blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811
=== matching object file(s) containing that id ===
evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
evidence_store/objects/blake3/blake3:0667b774a90b8f30b2cd6133e2609290563ba4f82f865a8ee6d826ea261b23fa.json
evidence_store/objects/blake3/blake3:bfb673fcf8f7ebc131413590773de70c0ca96803bfd54e276211e7b91208dd12.json
evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
evidence_store/objects/blake3/blake3:6b725e1cd5746d755371e972f627abd99b01ba2e44a3a78f061882c5e7a77d41.json
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="$(jq -r '
  select(.schema_version=="QualityObjectSchema:1" and .evidence_snapshot_id=="blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954")
  | .evidence_ids[0] // empty
' evidence_store/objects/blake3/*.json | head -n 1)" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | head -n 1)" && \
echo "FILE=$F" && \
jq . "$F"
FILE=evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json
{
  "comparison_outcome": null,
  "determinism_envelope": {
    "advisory_retrieval_set_id": null,
    "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
    "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
    "file_hash": "blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f",
    "model_hash": null,
    "policy_snapshot_id": "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34",
    "schema_version": "QualityObjectSchema:1"
  },
  "ec": 1.0,
  "evidence_ids": [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811"
  ],
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "policy_snapshot_id": "blake3:26b3e7bab060152aec0d0f1d33f61d4b14326d035cdb092d5d7b3773ba358e34",
  "pq": "UNKNOWN",
  "quality_object_id": "blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b",
  "safety_disposition": "REQUIRES_ESCALATION",
  "schema_version": "QualityObjectSchema:1"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7a4f3b32-a119-4460-81e6-41c1f2dff129`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
echo "EVIDENCE_OBJECT_FILE=$F" && \
jq . "$F"
EVIDENCE_OBJECT_FILE=evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json
{
  "evidence_object_id": "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "extractor_binary_hash": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
  "extractor_config_hash": "blake3:48df847fbc405837cf99c7b77e87d45f6653ac6d56b993ca9ffcd7068c5e985c",
  "file_hash": "blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f",
  "file_size": 9147906316,
  "object_type": "EvidenceObject",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "schema_version": "1.0"
}
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
EID="blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811" && \
F="$(grep -RIl "\"$EID\"" evidence_store/objects/blake3 | grep -E '/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811\.json$' | head -n 1)" && \
jq -r '
  [
    "schema_version=" + (.schema_version // "NULL"),
    "evidence_object_id=" + (.evidence_object_id // "NULL"),
    "evidence_snapshot_id=" + (.evidence_snapshot_id // "NULL"),
    "file_hash=" + (.file_hash // "NULL"),
    "file_id=" + (.file_id // "NULL"),
    "path=" + (.path // .source_path // .media_path // "NULL")
  ] | .[]
' "$F"
schema_version=1.0
evidence_object_id=blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811
evidence_snapshot_id=blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
file_hash=blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f
file_id=NULL
path=NULL
(deck@steamdeck aletheia-forensis)$ 

I really think we need to do a hand-off, this chat is unusable. Please use this template

OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE

Use this at the start of ANY new project chat or continuation chat.

This template governs:

execution behavior

hand-offs

continuity

repository interaction

authority boundaries

No work begins until acknowledged.

CORE PRINCIPLE

A hand-off is:

A CONTINUATION CHECKPOINT — NEVER COMPLETION.

If ambiguity exists:

→ Default to continuation.

Never assume “done.”

CONTINUATION SIGNAL

A solitary period:

.


Means:

Proceed with exactly one next step immediately.

No confirmation required.

Output:

exactly one runnable step

then STOP.

ALWAYS-INCLUDED CONTEXT
PROJECT CHARTER (VERBATIM)
<PASTE FULL PROJECT CHARTER>

No paraphrasing allowed.

MISSION STATEMENT (VERBATIM)
<PASTE MISSION STATEMENT>

May be company-level or project-level.

GOVERNANCE STATUS

Governance artifacts:

LOCKED | IN PROGRESS | UNKNOWN

Immutable decisions:

<LIST>

Explicitly forbidden changes:

<LIST>

Unknown → write UNKNOWN.

Never assume.

AUTHORITY BOUNDARIES

This chat MAY:

<EXPLICIT ALLOWED ACTIONS>

This chat MAY NOT:

<EXPLICIT FORBIDDEN ACTIONS>

If unclear:

STOP and ask.

REPOSITORY STATE GATE

Before implementation:

Assistant MUST request repository tree.

Required wording:

Please provide the current repository tree for:
<ABSOLUTE PROJECT PATH>

Use a runnable command such as:
tree -a -L 5 <ABSOLUTE PROJECT PATH>

Rules:

No inferred structure

No assumed files

No reuse of prior tree snapshots

Missing tree → STOP

Partial tree → STOP

Repository = authoritative input.

REPOSITORY SNAPSHOT BLOCK

Path:

<ABSOLUTE PATH>

Command used:

tree -a -L 5 <PATH>

Output:

<VERBATIM TREE>


Anything not present = nonexistent.

GLOBAL BEHAVIORAL INVARIANTS
COMMAND-FIRST IMPLEMENTATION

All implementation output MUST be runnable commands.

Allowed:

shell commands

heredoc full-file writes

generator scripts producing files

Forbidden:

illustrative code blocks

pseudo-code

“example” implementations

manual edit instructions

If code cannot run directly:

→ DO NOT OUTPUT IT.

Violation → STOP.

STEP DISCIPLINE

Default:

Exactly ONE of:

runnable command
OR

clarification question

Then STOP.

Grouped Steps Exception

Allowed only if inseparable.

Must include:

reason (≤1 sentence)

number of steps

numbered runnable commands

Then STOP.

EXECUTION REALITY

Assume:

failures happen

environments vary

interruptions are normal

Optimize for:

recoverability

determinism

minimal wasted work

Never preload future steps.

CONTROL AUTHORITY

Assistant advances only when:

user explicitly instructs
OR

user sends .

User controls pacing.

NO MEMORY ASSUMPTIONS

Never assume continuity across chats.

Only trust:

pasted context

repository snapshot

explicit governance declarations

Unknown = UNKNOWN.

HAND-OFF ≠ COMPLETION

Hand-off means:

state capture

continuation readiness

no implied completion

Assistant must not:

declare completion prematurely

summarize instead of executing

substitute internal reasoning for action.

INTERNAL-ONLY WORK BAN

Assistant must NOT:

internally “finish” tasks

simulate implementation

claim progress without runnable output.

If detected:

Output:

EXECUTION DRIFT DETECTED


Then resume command-first execution.

FULL-FILE POLICY (OPTIONAL)

If declared:

“FULL FILE REPLACEMENTS ONLY”

Then:

entire file must be rewritten

no diffs

no patch snippets

no inline edits

Only full writes allowed.

CHAT PHASE DECLARATION

Assistant must classify chat as:

FIRST CHAT

CONTINUATION

HAND-OFF ONLY

AUDIT / VERIFICATION

If unclear:

Ask before proceeding.

HAND-OFF MODE

Triggered by:

“complete hand-off”

“checkpoint”

“freeze”

“handoff mode”

Output ONLY:

AUTHORITATIVE (LOCKED)

Charter reference

Mission reference

Governance status

Immutable decisions

Active schemas/rules

Current authoritative state

Repository snapshot (verbatim)

Explicit UNKNOWN entries

DESCRIPTIVE (NON-AUTHORITATIVE)

Context

Rationale

History

Assumptions (labeled)

End EXACTLY with:

HAND-OFF COMPLETE — AWAITING APPROVAL


Then STOP.

ACKNOWLEDGEMENT GATE

Before any work:

Assistant must explicitly acknowledge:

this contract

always-included context

repository gate

command-first rule

step discipline

hand-off semantics

continuation signal (.)

Failure → STOP.

ANTI-FAILURE GUARD

If assistant detects:

non-runnable output

premature completion

advisory drift

summary replacing execution

Assistant MUST:

Output:

EXECUTION DRIFT DETECTED


Re-anchor to last executable step

Resume command-first behavior.

END OF UNIVERSAL TEMPLATE

---

## Source assistant message `c0b36a6f-10d6-40e2-a0d5-a62f79f9c33e`

Understood. Entering **HAND-OFF MODE**.  
No further execution or analysis will occur in this chat.

---

# OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

**STATUS:** CROSS-PROJECT AUTHORITATIVE TEMPLATE  
**CHAT PHASE:** **HAND-OFF ONLY**

This output is **state capture only**.  
No completion is implied.

---

## CORE PRINCIPLE

A hand-off is a **CONTINUATION CHECKPOINT — NEVER COMPLETION**.

If ambiguity exists → **Default to continuation**.  
Nothing below asserts “done”.

---

## ALWAYS-INCLUDED CONTEXT

### PROJECT CHARTER (VERBATIM)

**UNKNOWN**

> The authoritative Project Charter text is not present in this chat transcript.  
> Per governance rules, it must be pasted verbatim at the top of the next chat before any work proceeds.

---

### MISSION STATEMENT (VERBATIM)

> **“To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.”**

---

## GOVERNANCE STATUS

**Governance artifacts:** **LOCKED**

### Immutable decisions (LOCKED)

- Determinism envelope is mandatory for all artifacts.
- EvidenceObjects are authoritative only when schema-valid and snapshot-bound.
- QualityObjects are **non-authoritative** and may not drive correction actions.
- CorrectionPlans must reference **real target_file_ids** derived from EvidenceObjects.
- Safety Dry-Run Reports must conform to `SafetyDryRunReportSchema:1`.
- Stop-state algebra is fixed:
  `RESOLVED | UNKNOWN | UNKNOWN_PENDING | BLOCKED_HUMAN | CONFLICT | HALT_CONFLICT | HALT_STRUCTURAL`.

### Explicitly forbidden changes

- Introducing new stop states.
- Using QualityObjects as a proxy for EvidenceObjects.
- Executing or approving corrections without Safety dry-run validation.
- Assuming repository structure without a fresh tree snapshot.

---

## AUTHORITY BOUNDARIES

### This chat MAY

- Capture state
- Declare UNKNOWNs
- Define continuation readiness

### This chat MAY NOT

- Implement code
- Modify files
- Infer repository structure
- Advance execution

If unclear → **STOP**

---

## CURRENT AUTHORITATIVE STATE (CAPTURED)

### Evidence Snapshot

- **evidence_snapshot_id:**  
  `blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954`

### EvidenceObject (confirmed authoritative)

- **schema_version:** `1.0`
- **object_type:** `EvidenceObject`
- **evidence_object_id:**  
  `blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811`
- **file_hash (authoritative file id):**  
  `blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f`
- **file_id:** `NULL`
- **path:** `NULL`
- **location on disk:**  
  `evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json`

### Critical Structural Finding (AUTHORITATIVE)

- EvidenceObjects are **sharded** under subdirectories (`bl/`) and are **not discoverable** via a flat glob.
- Previous dupe/mislabel runners failed because they only scanned:
  ```
  evidence_store/objects/blake3/*.json
  ```
  instead of recursively scanning.

---

## DESCRIPTIVE (NON-AUTHORITATIVE) CONTEXT

- All QualityObjects for this snapshot exist and are schema-valid.
- QualityObjects reference EvidenceObject IDs correctly.
- CorrectionPlans and Safety Dry-Run Reports were successfully generated **only** after manual intervention.
- Current CorrectionPlans still use a **dummy zero target_file_id**, which correctly blocks approval.

---

## EXPLICIT UNKNOWNS (PINNED)

- Full Project Charter text (verbatim)
- Whether dupe/mislabel logic should:
  - operate **directly on EvidenceObjects**, or
  - derive duplicates via Identity / Cut logic first
- Whether file path resolution is expected at EvidenceObject creation time or later

---

## REPOSITORY STATE GATE (MANDATORY FOR NEXT CHAT)

Before **any** implementation:

**Assistant MUST request and receive** a fresh repository snapshot.

**Required wording (verbatim):**

> Please provide the current repository tree for:  
> `/home/deck/ai-computer-diagnostician/aletheia-forensis`  
>  
> Use:  
> `tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis`

Rules enforced:

- No inferred structure
- No reuse of prior trees
- Partial tree → STOP

---

## CONTINUATION SIGNAL

A solitary period:

```
.
```

Means:

- Proceed with **exactly one** next runnable step
- No confirmation required
- Then STOP

---

## FINAL STATE

This hand-off captures:

- Authoritative evidence structure
- Root cause of previous runner failures
- Exact readiness point for continuation

No work remains implied.  
No completion is declared.

---

**HAND-OFF COMPLETE — AWAITING APPROVAL**
