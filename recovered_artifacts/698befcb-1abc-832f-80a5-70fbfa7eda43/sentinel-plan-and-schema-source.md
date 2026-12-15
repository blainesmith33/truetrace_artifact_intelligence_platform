# Actual sentinel artifacts and schema/source evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9k. AI Operator _ Library Doctor_698befcb-1abc-832f-80a5-70fbfa7eda43.raw.json` (blob `26889e38ec76564cc2e0e2a13cac34046911aca0`); Markdown blob `47fc6516c1b69c8e13ffe17b3f767a31477f16e6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `46e38c62-2a7a-409f-a6f1-5827dc39f0e6`

(deck@steamdeck aletheia-forensis)$ ls -lh \
evidence_store/reports/safety_bundle/blake3/blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json \
evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json \
evidence_store/reports/safety_bundle/blake3/blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
-rw-r--r-- 1 deck deck 1.3K Feb 10 19:49 evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
-rw-r--r-- 1 deck deck  576 Feb 10 19:49 evidence_store/reports/safety_bundle/blake3/blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
-rw-r--r-- 1 deck deck 1.1K Feb 10 19:49 evidence_store/reports/safety_bundle/blake3/blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0ef5cea0-6ce3-4c30-a34e-bd93a2a9a5cd`

(deck@steamdeck aletheia-forensis)$ sed -n '1,200p' evidence_store/reports/safety_bundle/blake3/blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
{
  "approval_request_allowed": false,
  "artifact_id": "blake3:66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94",
  "artifact_type": "DryRunReport",
  "cannot_happen": [],
  "created_utc": "2026-02-11T02:49:33Z",
  "evidence_snapshot_id": "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
  "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
  "inputs": {
    "plan_ids": [
      "blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f"
    ],
    "upstream_object_ids": [
      "blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f"
    ]
  },
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "schema_version": "SafetyDryRunReportSchema:1",
  "stop_state": "BLOCKED_HUMAN",
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
  "would_happen": [
    {
      "action": "MARK_REDUNDANT",
      "notes": "DRY_RUN_ONLY",
      "reversible": true,
      "target_ids": [
        "blake3:0000000000000000000000000000000000000000000000000000000000000000"
      ]
    }
  ],
  "would_not_happen": [
    "NO_FILES_MODIFIED_DRY_RUN_ONLY"
  ]
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c339509e-3403-4449-a12d-0232d33576db`

(deck@steamdeck aletheia-forensis)$ sed -n '1,200p' evidence_store/plans/correction_plans/blake3/blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
{
  "created_timestamp_utc": "2026-02-11T01:05:56Z",
  "dry_run_only": true,
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "plan_hash": "blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f",
  "plan_id": "blake3:ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "collision_check": {
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY",
        "performed": false
      },
      "item_id": "blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2",
      "justification": {
        "duplicate_object_ids": [],
        "evidence_ids": [
          "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
        ],
        "mislabel_object_ids": []
      },
      "preconditions": [
        "NO_DUPLICATES_DETECTED"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000"
    }
  ],
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "requires_subsystem5_approval": true,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "schema_version": "CorrectionPlanSchema:1",
  "stop_state": "RESOLVED",
  "toolchain_manifest_id": "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe"
}(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f96bac1f-47e6-4dec-86f9-390bf659ff24`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "target_file_id|0000000000000000000000000000000000000000000000000000000000000000|blake3:0{64}" src/aletheia_forensis
src/aletheia_forensis/tests/test_correction_apply.py
49:                target_file_id="blake3:" + "1" * 64,
111:                target_file_id="blake3:" + "1" * 64,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py
18:                target_file_id="blake3:" + "1" * 64,

src/aletheia_forensis/tests/test_safety_from_correction_plan.py
16:                target_file_id="blake3:" + "1" * 64,
22:                target_file_id="blake3:" + "3" * 64,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
53:                    target_file_id=_fake_id("f"),
72:            target_file_id=_fake_id("fileB"),
77:            target_file_id=_fake_id("fileA"),

src/aletheia_forensis/tests/test_correction_dry_run.py
18:                target_file_id="blake3:" + "1" * 64,

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
70:            target_file_id=b,

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
40:        target_file_id=_fake_id("a"),
59:        target_file_id=_fake_id("a"),
78:        target_file_id=_fake_id("a"),
96:        target_file_id=_fake_id("a"),
114:        target_file_id=_fake_id("a"),

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
28:            target_file_id=_fake_id("b"),
33:            target_file_id=_fake_id("a"),

src/aletheia_forensis/dupe_mislabel/correction_plan.py
41:    target_file_id: str
98:            "target_file_id": pi.target_file_id,

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
53:          "target_file_id",
67:          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
82:            target_file_id=DUMMY_ZERO_FILE_ID,
181:                    target_file_id=_file_id_from_evidence_obj(redundant),

src/aletheia_forensis/safety/from_correction_plan.py
68:        target = it.get("target_file_id")

src/aletheia_forensis/runners/correction_apply.py
233:        target_file_id = str(it.get("target_file_id") or "")
241:                    "target_file_id": target_file_id,
247:        cur_abs = _resolve_current_abs(media_root=media_root, file_id=target_file_id, file_map=file_map)
253:                    "target_file_id": target_file_id,
287:                "target_file_id": target_file_id,
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d00e0ebb-edf8-441b-b979-6c16192e4266`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,240p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
# src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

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
    """
    Load all JSON objects under the EvidenceObject store root.

    CRITICAL:
    EvidenceObjects are sharded under subdirectories (e.g. bl/), so discovery MUST be recursive.
    Determinism: iterate paths in sorted order.
    """
    out: List[Dict[str, Any]] = []
    if not objects_root.exists():
        return out

    # Deterministic recursive scan (supports sharded directories like bl/).
    paths = sorted(
        (p for p in objects_root.rglob("*.json") if p.is_file()),
        key=lambda p: p.as_posix(),
    )

    for p in paths:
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
    # CorrectionPlanSchema:1 requires non-empty plan_items, so we emit a "guarded" dummy item.
    items: List[PlanItemInput] = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=DUMMY_ZERO_FILE_ID,
            duplicate_object_ids=[],
            mislabel_object_ids=[],
            evidence_ids=[evidence_snapshot_id],
            preconditions=["NO_DUPLICATES_DETECTED"],
        )
    ]
    return build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
    ap.add_argument("--repo-root", required=True)
    ap.add_argument("--policy-snapshot-id", required=True)
    ap.add_argument("--evidence-snapshot-id", required=True)
    ap.add_argument("--toolchain-manifest-id", required=True)
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    objects_root = repo_root / "evidence_store" / "objects" / "blake3"

    all_objs = _load_objects(objects_root)

    evidence_objs = [
        o
        for o in all_objs
        if _is_probable_evidence_object(o) and o.get("evidence_snapshot_id") == args.evidence_snapshot_id
    ]

    # Deterministic ordering so that "keep first, mark rest redundant" is stable.
    evidence_objs = sorted(
        evidence_objs,
        key=lambda o: (
            str(o.get("file_hash") or o.get("file_id") or ""),
            str(o.get("evidence_object_id") or ""),
        ),
    )

    # If we still have no EvidenceObjects, that means your pipeline never persisted them.
    # Emit a guarded NO-OP plan (schema-valid), not a crash.
    if len(evidence_objs) < 2:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
        )
        print(json.dumps(plan, indent=2))
        return 0

    # Tier-1 duplicate detection: same authoritative file_id/file_hash.
    by_file_id: Dict[str, List[Dict[str, Any]]] = {}
    for eo in evidence_objs:
        fid = _file_id_from_evidence_obj(eo)
        by_file_id.setdefault(fid, []).append(eo)

    duplicate_objects: List[Dict[str, Any]] = []
    plan_items: List[PlanItemInput] = []

    for fid, group in sorted(by_file_id.items(), key=lambda kv: kv[0]):
        if len(group) < 2:
            continue

        # Deterministic: compare all pairs in the group
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                a = group[i]
                b = group[j]

                dup = build_duplicate_object(
                    policy_snapshot_id=args.policy_snapshot_id,
                    evidence_snapshot_id=args.evidence_snapshot_id,
                    toolchain_manifest_id=args.toolchain_manifest_id,
                    file_a_id=fid,
                    file_b_id=fid,
                    tier=TIER_1,
                    file_hash_a=fid,
                    file_hash_b=fid,
                    identity_stop_state_a="UNKNOWN",
                    identity_stop_state_b="UNKNOWN",
                    policy_lineage_compatible=True,
                    evidence_ids=[args.evidence_snapshot_id],
                )
                duplicate_objects.append(dup)

        # Deterministic redundant choice: keep first, mark the rest redundant
        keep = group[0]
        _ = keep  # explicitly unused; keep exists to document intent
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[
                        d.get("duplicate_object_id")
                        for d in duplicate_objects
                        if d.get("file_a_id") == fid
                    ],
                    mislabel_object_ids=[],
                    evidence_ids=[args.evidence_snapshot_id],
                    preconditions=[],
                )
            )

    if not plan_items:
        plan = _build_noop_plan(
            policy_snapshot_id=args.policy_snapshot_id,
            evidence_snapshot_id=args.evidence_snapshot_id,
            toolchain_manifest_id=args.toolchain_manifest_id,
        )
        print(json.dumps(plan, indent=2))
        return 0

    plan = build_correction_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_ids=[args.evidence_snapshot_id],
        toolchain_manifest_id=args.toolchain_manifest_id,
        plan_items=plan_items,
        dry_run_only=True,
        requires_subsystem5_approval=True,
        reversibility_statement="DRY_RUN_ONLY_LOCAL_DUPLICATE_RESOLUTION",
    )
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8ae2ad76-a7fc-4776-b6e3-28b20e6b6f4d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && cat src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "CorrectionPlanSchema:1",
  "title": "CorrectionPlanSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "plan_id",
    "plan_hash",
    "policy_snapshot_id",
    "evidence_snapshot_ids",
    "toolchain_manifest_id",
    "created_timestamp_utc",
    "dry_run_only",
    "requires_subsystem5_approval",
    "reversibility_statement",
    "plan_items",
    "stop_state"
  ],
  "properties": {
    "schema_version": { "const": "CorrectionPlanSchema:1" },

    "plan_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
    "plan_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "policy_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "evidence_snapshot_ids": {
      "type": "array",
      "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
      "minItems": 1
    },

    "toolchain_manifest_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

    "created_timestamp_utc": { "type": "string", "format": "date-time" },

    "dry_run_only": { "const": true },
    "requires_subsystem5_approval": { "const": true },

    "reversibility_statement": { "type": "string", "minLength": 1 },

    "plan_items": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "item_id",
          "action_type",
          "target_file_id",
          "justification",
          "preconditions",
          "reversal_recipe",
          "collision_check"
        ],
        "properties": {
          "item_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "action_type": {
            "type": "string",
            "enum": ["PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"]
          },

          "target_file_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },

          "proposed_path": { "type": "string" },
          "proposed_name": { "type": "string" },

          "justification": {
            "type": "object",
            "additionalProperties": false,
            "required": ["duplicate_object_ids", "mislabel_object_ids", "evidence_ids"],
            "properties": {
              "duplicate_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "mislabel_object_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              },
              "evidence_ids": {
                "type": "array",
                "items": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }
              }
            }
          },

          "preconditions": { "type": "array", "items": { "type": "string" } },

          "reversal_recipe": { "type": "string", "minLength": 1 },

          "collision_check": {
            "type": "object",
            "additionalProperties": false,
            "required": ["performed", "collision_detected", "details"],
            "properties": {
              "performed": { "type": "boolean" },
              "collision_detected": { "type": "boolean" },
              "details": { "type": "string" }
            }
          }
        },
        "allOf": [
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_RENAME" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_name"] }
          },
          {
            "if": {
              "properties": { "action_type": { "const": "PROPOSE_MOVE" } },
              "required": ["action_type"]
            },
            "then": { "required": ["proposed_path"] }
          }
        ]
      }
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
    }
  }
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `29e5f20c-9efd-4062-aa7a-e2a29d6fa527`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "DUMMY_ZERO_FILE_ID|NO_OP_NO_TIER1_DUPLICATES_DETECTED|\"minItems\": 1|plan_items.*minItems|NO_DUPLICATES_DETECTED" src/aletheia_forensis
src/aletheia_forensis/archive/naming_schemas.py
197:            "minItems": 1,

src/aletheia_forensis/quality/quality_object_schema_v1.json
19:      "minItems": 1

src/aletheia_forensis/archive/schemas/UnresolvedItemEntrySchema_1.json
43:      "minItems": 1,

src/aletheia_forensis/archive/schemas/UnresolvedListSchema_1.json
55:            "minItems": 1,

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
32:      "minItems": 1
46:      "minItems": 1,

src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json
37:      "minItems": 1,

src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json
32:      "minItems": 1

src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json
39:        "identity_scope_ids": { "type": "array", "minItems": 1, "items": { "type": "string" } },
40:        "allowed_issue_types": { "type": "array", "minItems": 1, "items": { "type": "string" } }

src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json
31:      "minItems": 1

src/aletheia_forensis/operator/schemas/DoctorReportSchema_1.json
38:        "identity_scope_ids": { "type": "array", "minItems": 1, "items": { "type": "string" } },
39:        "allowed_issue_types": { "type": "array", "minItems": 1, "items": { "type": "string" } }
45:      "minItems": 1,
60:      "minItems": 1,
82:            "minItems": 1,

src/aletheia_forensis/safety/schemas/PlanSchema_1.json
24:      "minItems": 1

src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json
23:      "minItems": 1,
28:      "minItems": 1,

src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json
40:      "minItems": 1

src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json
87:          "minItems": 1
113:      "minItems": 1,

src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json
33:      "minItems": 1

src/aletheia_forensis/schema/schemas/identity_object.schema.json
110:      "minItems": 1
119:      "minItems": 1,
147:            "minItems": 1
168:          "minItems": 1,

src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
38:          "minItems": 1
43:          "minItems": 1
51:      "minItems": 1
56:      "minItems": 1
91:          "minItems": 1
106:          "minItems": 1

src/aletheia_forensis/schema/schemas/file_location_index.schema.json
31:      "minItems": 1,
49:          "minItems": 1,

src/aletheia_forensis/operator/tests/test_doctor_report_schema.py
28:                "finding_code": "NO_DUPLICATES_DETECTED",

src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json
111:      "minItems": 1,

src/aletheia_forensis/advisory/schemas/RetrievalSetSchema_1.json
32:      "minItems": 1,

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
19:DUMMY_ZERO_FILE_ID = "blake3:" + ("0" * 64)
82:            target_file_id=DUMMY_ZERO_FILE_ID,
86:            preconditions=["NO_DUPLICATES_DETECTED"],
96:        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `14b444f9-30c6-4730-a3d1-8f7b5a8bb9e2`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && cat src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SafetyDryRunReportSchema:1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "artifact_type",
    "artifact_id",
    "created_utc",
    "evidence_snapshot_id",
    "policy_snapshot_id",
    "inputs",
    "would_happen",
    "would_not_happen",
    "cannot_happen",
    "stop_state",
    "approval_request_allowed"
  ],
  "properties": {
    "schema_version": { "const": "SafetyDryRunReportSchema:1" },
    "artifact_type": { "const": "DryRunReport" },
    "artifact_id": { "type": "string", "minLength": 10 },
    "created_utc": { "type": "string", "minLength": 10 },

    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
    "policy_snapshot_id": { "type": "string", "minLength": 10 },
    "toolchain_manifest_id": { "type": "string", "minLength": 10 },

    "inputs": {
      "type": "object",
      "additionalProperties": false,
      "required": ["plan_ids", "upstream_object_ids"],
      "properties": {
        "plan_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "upstream_object_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        }
      }
    },

    "would_happen": {
      "type": "array",
      "items": { "$ref": "#/$defs/plan_step" },
      "minItems": 1
    },
    "would_not_happen": {
      "type": "array",
      "items": { "type": "string", "minLength": 1 },
      "minItems": 1
    },
    "cannot_happen": {
      "type": "array",
      "items": { "$ref": "#/$defs/cannot_item" },
      "minItems": 0
    },

    "stop_state": { "$ref": "#/$defs/stop_state" },
    "approval_request_allowed": { "type": "boolean" },

    "explanation": { "type": "string" }
  },
  "$defs": {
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
    "plan_step": {
      "type": "object",
      "additionalProperties": false,
      "required": ["action", "target_ids", "reversible"],
      "properties": {
        "action": { "type": "string", "minLength": 1 },
        "target_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "reversible": { "type": "boolean" },
        "notes": { "type": "string" }
      }
    },
    "cannot_item": {
      "type": "object",
      "additionalProperties": false,
      "required": ["action", "blocked_by_object_ids", "reason"],
      "properties": {
        "action": { "type": "string", "minLength": 1 },
        "blocked_by_object_ids": {
          "type": "array",
          "items": { "type": "string", "minLength": 10 },
          "minItems": 1
        },
        "reason": { "type": "string", "minLength": 1 }
      }
    }
  }
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f5cdf9b6-a2fd-4c20-8acf-d64c54312540`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/safety/from_correction_plan.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping

from aletheia_forensis.ids.primitives import blake3_id
from aletheia_forensis.util.canonical_json import canonical_json_bytes

from .validate import validate_safety_artifact


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _id_from_obj(prefix: str, obj: Mapping[str, Any]) -> str:
    payload = (prefix + "\n").encode("utf-8") + canonical_json_bytes(obj) + b"\n"
    return blake3_id(payload)


@dataclass(frozen=True)
class SafetyBundle:
    safety_plan: Dict[str, Any]
    dry_run_report: Dict[str, Any]
    approval_request: Dict[str, Any]


def build_dry_run_report(*, correction_plan: Mapping[str, Any]) -> Dict[str, Any]:
    """
    Build SafetyDryRunReportSchema:1 from CorrectionPlanSchema:1.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    plan_id = correction_plan.get("plan_id")
    if not isinstance(plan_id, str) or not plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    policy_snapshot_id = correction_plan.get("policy_snapshot_id")
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
        raise ValueError("correction_plan missing/invalid policy_snapshot_id")

    toolchain_manifest_id = correction_plan.get("toolchain_manifest_id")
    if not isinstance(toolchain_manifest_id, str) or not toolchain_manifest_id:
        raise ValueError("correction_plan missing/invalid toolchain_manifest_id")

    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
    if len(evidence_snapshot_ids) != 1:
        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
    evidence_snapshot_id = evidence_snapshot_ids[0]
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")

    plan_items = correction_plan.get("plan_items")
    if not isinstance(plan_items, list) or not plan_items:
        raise ValueError("correction_plan missing/invalid plan_items")

    would_happen: List[Dict[str, Any]] = []
    upstream_object_ids: List[str] = []

    for it in plan_items:
        if not isinstance(it, Mapping):
            continue
        action = it.get("action_type")
        target = it.get("target_file_id")
        if isinstance(action, str) and action and isinstance(target, str) and target:
            would_happen.append(
                {
                    "action": action,
                    "target_ids": [target],
                    "reversible": True,
                    "notes": "DRY_RUN_ONLY",
                }
            )

        just = it.get("justification")
        if isinstance(just, Mapping):
            for k in ("duplicate_object_ids", "mislabel_object_ids"):
                xs = just.get(k)
                if isinstance(xs, list):
                    for x in xs:
                        if isinstance(x, str) and x:
                            upstream_object_ids.append(x)

    if not would_happen:
        would_happen = [
            {"action": "NO_OP", "target_ids": [plan_id], "reversible": True, "notes": "NO_VALID_PLAN_ITEMS"}
        ]

    upstream_set = sorted(set(upstream_object_ids)) or [plan_id]

    dry_run_only = bool(correction_plan.get("dry_run_only") is True)
    requires_subsystem5_approval = bool(correction_plan.get("requires_subsystem5_approval") is True)
    approval_request_allowed = bool(requires_subsystem5_approval and (not dry_run_only))

    core_for_id: Dict[str, Any] = {
        "schema_version": "SafetyDryRunReportSchema:1",
        "artifact_type": "DryRunReport",
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "inputs": {
            "plan_ids": [plan_id],
            "upstream_object_ids": upstream_set,
        },
        "would_happen": would_happen,
        "would_not_happen": ["NO_FILES_MODIFIED_DRY_RUN_ONLY"],
        "cannot_happen": [],
        "stop_state": "RESOLVED",
        "approval_request_allowed": approval_request_allowed,
        "explanation": "Safety dry-run report derived from correction plan (no execution performed).",
    }

    artifact_id = _id_from_obj("SafetyDryRunReport:v1", core_for_id)

    report: Dict[str, Any] = dict(core_for_id)
    report["artifact_id"] = artifact_id
    report["created_utc"] = _now_utc_iso()

    validate_safety_artifact(report)
    return report


def build_safety_bundle_from_correction_plan(
    *,
    correction_plan: Mapping[str, Any],
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
) -> SafetyBundle:
    """
    Build:
      - SafetyPlanSchema:1
      - SafetyDryRunReportSchema:1
      - SafetyApprovalRequestSchema:1

    Bundle context: approval gating => BLOCKED_HUMAN for dry-run + approval request.
    """
    if not isinstance(correction_plan, Mapping):
        raise TypeError("correction_plan must be a mapping")

    upstream_plan_id = correction_plan.get("plan_id")
    if not isinstance(upstream_plan_id, str) or not upstream_plan_id:
        raise ValueError("correction_plan missing/invalid plan_id")

    # ---- SafetyPlanSchema:1 (STRICT) ----
    safety_plan: Dict[str, Any] = {
        "schema_version": "SafetyPlanSchema:1",
        "artifact_type": "SafetyPlan",
        "plan_id": _id_from_obj(
            "SafetyPlan:v1",
            {
                "evidence_snapshot_id": evidence_snapshot_id,
                "policy_snapshot_id": policy_snapshot_id,
                "toolchain_manifest_id": toolchain_manifest_id,
                "upstream_plan_ids": [upstream_plan_id],
            },
        ),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "upstream_plan_ids": [upstream_plan_id],
    }
    validate_safety_artifact(safety_plan)

    # ---- Dry run report ----
    dry = dict(build_dry_run_report(correction_plan=correction_plan))
    dry["stop_state"] = "BLOCKED_HUMAN"
    validate_safety_artifact(dry)

    # ---- Scope lock (required by SafetyApprovalRequestSchema:1) ----
    # Deterministic digests derived from the exact plan_ids + dry_run_report_id (actions)
    # and from the stable non-action bindings (non_actions).
    actions_material = {
        "plan_ids": [upstream_plan_id],
        "dry_run_report_id": dry["artifact_id"],
    }
    non_actions_material = {
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
    }

    scope_lock = {
        "actions_digest": _id_from_obj("SafetyScopeLock:actions:v1", actions_material),
        "non_actions_digest": _id_from_obj("SafetyScopeLock:non_actions:v1", non_actions_material),
    }

    # ---- Approval request (STRICT) ----
    approval_core: Dict[str, Any] = {
        "schema_version": "SafetyApprovalRequestSchema:1",
        "artifact_type": "ApprovalRequest",
        "artifact_id": "",  # filled after hashing
        "created_utc": _now_utc_iso(),
        "evidence_snapshot_id": evidence_snapshot_id,
        "policy_snapshot_id": policy_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "plan_ids": [upstream_plan_id],
        "dry_run_report_id": dry["artifact_id"],
        "stop_state": "BLOCKED_HUMAN",
        "scope_lock": scope_lock,
        "explanation": "Approval request required to apply correction plan actions.",
    }

    # artifact_id is part of the schema; compute it from the object with artifact_id blanked.
    approval_for_id = dict(approval_core)
    approval_for_id["artifact_id"] = ""  # canonical stable slot
    approval_core["artifact_id"] = _id_from_obj("SafetyApprovalRequest:v1", approval_for_id)

    validate_safety_artifact(approval_core)

    return SafetyBundle(
        safety_plan=dict(safety_plan),
        dry_run_report=dry,
        approval_request=dict(approval_core),
    )(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ac9b46f6-02ae-4f69-92d5-8093cde61176`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
)
from aletheia_forensis.dupe_mislabel.ids import blake3_id_from_obj


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_plan_item_ids_deterministic_and_sorted():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    e1 = _fake_id("e1")
    e2 = _fake_id("e2")

    items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=_fake_id("b"),
            evidence_ids=[e2, e1],  # intentionally unsorted
        ),
        PlanItemInput(
            action_type=ACTION_PROPOSE_MOVE,
            target_file_id=_fake_id("a"),
            proposed_path="movies/whatever.mkv",
            evidence_ids=[e1],
        ),
    ]

    plan = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    plan_items = plan["plan_items"]
    ids = [pi["item_id"] for pi in plan_items]
    assert ids == sorted(ids)

    for pi in plan_items:
        core = dict(pi)
        core.pop("item_id", None)
        assert blake3_id_from_obj(core) == pi["item_id"]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7ef1fba1-4cac-4d37-8ce4-e09c0d524904`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/correction_plan.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence

from .ids import blake3_id_from_obj
from .validate import validate_artifact


ACTION_PROPOSE_RENAME = "PROPOSE_RENAME"
ACTION_PROPOSE_MOVE = "PROPOSE_MOVE"
ACTION_MARK_REDUNDANT = "MARK_REDUNDANT"
ACTION_GROUP_UNDER_CANONICAL = "GROUP_UNDER_CANONICAL"

_ALLOWED_ACTIONS = {
    ACTION_PROPOSE_RENAME,
    ACTION_PROPOSE_MOVE,
    ACTION_MARK_REDUNDANT,
    ACTION_GROUP_UNDER_CANONICAL,
}

_FORBIDDEN_ACTIONS = {
    "DELETE",
    "OVERWRITE",
    "TRANSCODE",
    "REMUX",
    "MUTATE_METADATA",
}

STOP_STATE_RESOLVED = "RESOLVED"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class PlanItemInput:
    action_type: str
    target_file_id: str
    proposed_path: Optional[str] = None
    proposed_name: Optional[str] = None
    duplicate_object_ids: Optional[Sequence[str]] = None
    mislabel_object_ids: Optional[Sequence[str]] = None
    evidence_ids: Optional[Sequence[str]] = None
    preconditions: Optional[Sequence[str]] = None

    # Schema wants reversal_recipe as a string
    reversal_recipe: str = "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME"


class CorrectionPlanError(ValueError):
    pass


def build_correction_plan(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_ids: Sequence[str],
    toolchain_manifest_id: str,
    plan_items: Sequence[PlanItemInput],
    reversibility_statement: str,
    dry_run_only: bool = True,
    requires_subsystem5_approval: bool = True,
) -> Dict[str, Any]:
    """
    LOCKED enforcement:
    - dry_run_only MUST be true (hard-fail if false)
    - requires_subsystem5_approval MUST be true (hard-fail if false)
    - Forbidden operations MUST hard-fail
    - Deterministic plan_hash from canonical content
    """

    if dry_run_only is not True:
        raise CorrectionPlanError("Violation: dry_run_only must be true")
    if requires_subsystem5_approval is not True:
        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
    if not reversibility_statement:
        raise CorrectionPlanError("Missing reversibility_statement")

    built_items: List[Dict[str, Any]] = []

    for pi in plan_items:
        if pi.action_type in _FORBIDDEN_ACTIONS:
            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
        if pi.action_type not in _ALLOWED_ACTIONS:
            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")

        if pi.action_type in (ACTION_PROPOSE_RENAME, ACTION_PROPOSE_MOVE):
            if (pi.proposed_path is None) and (pi.proposed_name is None):
                raise CorrectionPlanError(
                    f"{pi.action_type} requires proposed_path and/or proposed_name"
                )

        item_core: Dict[str, Any] = {
            "action_type": pi.action_type,
            "target_file_id": pi.target_file_id,
            "justification": {
                "duplicate_object_ids": sorted(set(pi.duplicate_object_ids or [])),
                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
                "evidence_ids": sorted(set(pi.evidence_ids or [])),
            },
            "preconditions": list(pi.preconditions or []),

            # Schema requires reversal_recipe as a string
            "reversal_recipe": pi.reversal_recipe,

            # Schema requires collision_check object with performed/collision_detected/details
            # For this subsystem: we DO NOT touch filesystem, so checks are "not performed".
            "collision_check": {
                "performed": False,
                "collision_detected": False,
                "details": "NOT_PERFORMED_DRY_RUN_ONLY",
            },
        }

        # Omit optional fields entirely when not present (schema does not allow null)
        if pi.proposed_path is not None:
            item_core["proposed_path"] = pi.proposed_path
        if pi.proposed_name is not None:
            item_core["proposed_name"] = pi.proposed_name

        item_id = blake3_id_from_obj(item_core)
        item = dict(item_core)
        item["item_id"] = item_id
        built_items.append(item)

    built_items.sort(key=lambda x: x["item_id"])

    core_for_hash: Dict[str, Any] = {
        "schema_version": "CorrectionPlanSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_ids": sorted(set(evidence_snapshot_ids)),
        "toolchain_manifest_id": toolchain_manifest_id,
        "created_timestamp_utc": _now_utc_iso(),
        "dry_run_only": True,
        "requires_subsystem5_approval": True,
        "reversibility_statement": reversibility_statement,
        "plan_items": built_items,
        "stop_state": STOP_STATE_RESOLVED,
    }

    # Deterministic IDs from canonical core (minus timestamp — but timestamp is inside core now).
    # We must keep determinism: therefore plan_hash must NOT depend on created_timestamp_utc.
    # We compute the hash from a timestamp-free canonical object.
    core_for_hash_id = dict(core_for_hash)
    core_for_hash_id.pop("created_timestamp_utc", None)

    plan_hash = blake3_id_from_obj(core_for_hash_id)

    obj = dict(core_for_hash)
    obj["plan_hash"] = plan_hash
    obj["plan_id"] = plan_hash

    validate_artifact(obj)
    return obj

__all__ = [
    "PlanItemInput",
    "CorrectionPlanError",
    "build_correction_plan",
    "ACTION_PROPOSE_RENAME",
    "ACTION_PROPOSE_MOVE",
    "ACTION_MARK_REDUNDANT",
    "ACTION_GROUP_UNDER_CANONICAL",
]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `405cdc0f-ea8c-4ee3-9527-9ee6949cc8ab`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/validate.py
from __future__ import annotations

from dataclasses import dataclass
from importlib import resources
from typing import Any, Dict

import jsonschema


class SchemaVersionError(ValueError):
    pass


class SchemaValidationError(ValueError):
    pass


# Locked schema versions (v1.0)
SCHEMA_FILES: dict[str, str] = {
    "DuplicateObjectSchema:1": "duplicate_object.schema.json",
    "MislabelObjectSchema:1": "mislabel_object.schema.json",
    "DuplicateClusterSchema:1": "duplicate_cluster.schema.json",
    "CorrectionPlanSchema:1": "correction_plan.schema.json",
}


@dataclass(frozen=True)
class LoadedSchema:
    schema_version: str
    schema: Dict[str, Any]
    validator: jsonschema.Validator


def _load_schema(schema_version: str) -> LoadedSchema:
    if schema_version not in SCHEMA_FILES:
        raise SchemaVersionError(f"Unsupported schema_version: {schema_version}")

    fname = SCHEMA_FILES[schema_version]
    data = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath(fname).read_text(encoding="utf-8")

    import json
    schema = json.loads(data)

    validator = jsonschema.Draft7Validator(schema)
    return LoadedSchema(schema_version=schema_version, schema=schema, validator=validator)


def validate_artifact(obj: Dict[str, Any]) -> None:
    """
    Strict schema enforcement:
    - unknown schema_version => hard-fail
    - jsonschema validation errors => hard-fail
    """
    if "schema_version" not in obj:
        raise SchemaValidationError("Missing required field: schema_version")

    schema_version = obj["schema_version"]
    if not isinstance(schema_version, str):
        raise SchemaValidationError("schema_version must be a string")

    loaded = _load_schema(schema_version)

    errors = sorted(loaded.validator.iter_errors(obj), key=lambda e: e.path)
    if errors:
        msg = "; ".join([f"{'/'.join([str(p) for p in e.path]) or '<root>'}: {e.message}" for e in errors])
        raise SchemaValidationError(msg)

    # Locked additional enforcement: forbidden operations MUST hard-fail.
    if schema_version == "CorrectionPlanSchema:1":
        _validate_correction_plan_forbidden_ops(obj)


def _validate_correction_plan_forbidden_ops(plan: Dict[str, Any]) -> None:
    """
    Enforce "Forbidden: delete / overwrite / transcode/remux / metadata mutation
    Violations MUST hard-fail."
    """
    # Design defines allowed action_type enum; schema already constrains it.
    # This guard is here to hard-fail if additionalProperties or an altered enum
    # ever allows forbidden operations through.
    allowed = {"PROPOSE_RENAME", "PROPOSE_MOVE", "MARK_REDUNDANT", "GROUP_UNDER_CANONICAL"}
    for i, item in enumerate(plan.get("plan_items", [])):
        at = item.get("action_type")
        if at not in allowed:
            raise SchemaValidationError(f"CorrectionPlan forbidden action_type at plan_items[{i}]: {at!r}")

        # Optional: if future fields are introduced, we still do not allow "delete"/etc.
        # We hard-fail if any string field explicitly names forbidden operations.
        forbidden_tokens = ("delete", "overwrite", "transcode", "remux", "metadata_mutation")
        for k, v in item.items():
            if isinstance(v, str):
                lv = v.lower()
                if any(tok in lv for tok in forbidden_tokens):
                    raise SchemaValidationError(
                        f"CorrectionPlan forbidden operation token in plan_items[{i}].{k}"
                    )
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `43c04a5d-64e1-4b80-b109-c715af69c56d`

(1)(deck@steamdeck ~)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis/
(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && python3 - <<'PY'
from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
data = p.read_bytes()
print("PACKAGED_SCHEMA_PATH:", str(p))
print("PACKAGED_SCHEMA_BYTES:", len(data))
PY
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/usr/lib/python3.13/importlib/resources/_common.py", line 46, in wrapper
    return func(anchor)
  File "/usr/lib/python3.13/importlib/resources/_common.py", line 56, in files
    return from_package(resolve(anchor))
                        ~~~~~~~^^^^^^^^
  File "/usr/lib/python3.13/functools.py", line 931, in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/importlib/resources/_common.py", line 82, in _
    return importlib.import_module(cand)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/importlib/__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1310, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1310, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1324, in _find_and_load_unlocked
ModuleNotFoundError: No module named 'aletheia_forensis'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `429781bc-d465-4ee7-b7b0-97e6be5449a9`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src python3 - <<'PY'
from importlib import resources

p = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath("correction_plan.schema.json")
data = p.read_bytes()
print("PACKAGED_SCHEMA_PATH:", str(p))
print("PACKAGED_SCHEMA_BYTES:", len(data))
PY
PACKAGED_SCHEMA_PATH: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
PACKAGED_SCHEMA_BYTES: 4162
(deck@steamdeck aletheia-forensis)$ 
