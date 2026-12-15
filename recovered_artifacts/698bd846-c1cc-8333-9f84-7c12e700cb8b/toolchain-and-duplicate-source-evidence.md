# Actual source, manifest construction and duplicate evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9j. AI Operator _ Library Doctor_698bd846-c1cc-8333-9f84-7c12e700cb8b.raw.json` (blob `51c0399149a8112092982a8da11d6c442b763b11`); Markdown blob `572b94a8d83186734ef3b35c4be6826b66d1d86b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `67fd63fd-ef17-40d3-8b16-d0de3933a0c8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "evidence_store/objects/blake3/\*\.json|objects/blake3/\*\.json|glob\(|rglob\(|os\.listdir\(|Path\([^)]*objects[^)]*\)\.(glob|iterdir)\(" src/aletheia_forensis
src/aletheia_forensis/advisory/tests/test_import_boundary.py
38:    for p in root.rglob("*.py"):

src/aletheia_forensis/advisory/tests/test_non_consumption.py
50:    for p in root.rglob("*.py"):

src/aletheia_forensis/runners/quality_snapshot.py
125:    for p in root.rglob("*.json"):

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
47:    for p in objects_root.glob("*.json"):

src/aletheia_forensis/operator/tests/test_operator_import_boundary.py
15:    for p in base.rglob("*.py"):

src/aletheia_forensis/advisory/tests/test_advisory_import_boundary.py
101:    for path in advisory_root.rglob("*.py"):
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7281d29f-79ea-4589-a6c3-7b5742f5f52b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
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
        for redundant in group[1:]:
            plan_items.append(
                PlanItemInput(
                    action_type=ACTION_MARK_REDUNDANT,
                    target_file_id=_file_id_from_evidence_obj(redundant),
                    duplicate_object_ids=[d.get("duplicate_object_id") for d in duplicate_objects if d.get("file_a_id") == fid],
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
    raise SystemExit(main())
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f24aa59b-2dfb-4eeb-8301-8f2b95a1e45b`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot --repo-root . --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 --toolchain-manifest-id "$(PYTHONPATH=src ./.venv/bin/python - <<'PY'
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest
m = build_toolchain_manifest()
print(persist_toolchain_manifest(m, repo_root=".")["toolchain_manifest_id"])
PY
)"
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
TypeError: build_toolchain_manifest() missing 2 required keyword-only arguments: 'policy_snapshot_id' and 'tools'
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 216, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 194, in main
    plan = _build_noop_plan(
        policy_snapshot_id=args.policy_snapshot_id,
        evidence_snapshot_id=args.evidence_snapshot_id,
        toolchain_manifest_id=args.toolchain_manifest_id,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/dupe_mislabel_snapshot.py", line 89, in _build_noop_plan
    return build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
    ...<5 lines>...
        reversibility_statement="NO_OP_NO_TIER1_DUPLICATES_DETECTED",
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/correction_plan.py", line 156, in build_correction_plan
    validate_artifact(obj)
    ~~~~~~~~~~~~~~~~~^^^^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/validate.py", line 66, in validate_artifact
    raise SchemaValidationError(msg)
aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: toolchain_manifest_id: '' does not match '^blake3:[0-9a-f]{64}$'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9292abfc-a8dc-40d7-ac42-9c5f8f0e1b76`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "build_toolchain_manifest\(|collect_.*tools|enumerate_.*tools|toolchain_manifest" src/aletheia_forensis/toolchain
src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json
8:    "toolchain_manifest_id",
17:    "toolchain_manifest_id": {

src/aletheia_forensis/toolchain/__init__.py
8:from .build import build_toolchain_manifest, toolchain_manifest_core_for_id
9:from .validate import validate_toolchain_manifest_strict
10:from .persist import persist_toolchain_manifest
16:    "toolchain_manifest_core_for_id",
17:    "build_toolchain_manifest",
18:    "validate_toolchain_manifest_strict",
19:    "persist_toolchain_manifest",

src/aletheia_forensis/toolchain/build.py
6:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
21:def toolchain_manifest_core_for_id(
41:def build_toolchain_manifest(
54:    - toolchain_manifest_id is derived from core material using typed payload hashing.
61:    core = toolchain_manifest_core_for_id(
67:    toolchain_manifest_id = compute_toolchain_manifest_id(core)
73:            "toolchain_manifest_id": toolchain_manifest_id,

src/aletheia_forensis/toolchain/persist.py
7:from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
9:from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
10:from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError
17:def persist_toolchain_manifest(
20:    toolchain_manifest: Dict[str, Any],
27:    - Requires stored toolchain_manifest_id matches recomputed ID
29:        evidence_store/objects/blake3/<toolchain_manifest_id>.json
34:    validate_toolchain_manifest_strict(toolchain_manifest)
37:    core = toolchain_manifest_core_for_id(
38:        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
39:        platform_fp=toolchain_manifest["platform_fingerprint"],
40:        tools=toolchain_manifest["tools"],
41:        schema_version=toolchain_manifest["schema_version"],
43:    recomputed = compute_toolchain_manifest_id(core)
44:    claimed = toolchain_manifest["toolchain_manifest_id"]
50:    payload_bytes = canonical_json_bytes(toolchain_manifest)

src/aletheia_forensis/toolchain/validate.py
34:    schema_path = here / "schemas" / "toolchain_manifest.schema.json"
43:def validate_toolchain_manifest_strict(obj: Dict[str, Any]) -> None:
63:    tid = obj.get("toolchain_manifest_id")
65:        raise ToolchainManifestValidationError("toolchain_manifest_id must be 'blake3:<hex>'")
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0775bb22-51bb-4537-8f30-7592e45afc4a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,140p' src/aletheia_forensis/toolchain/build.py
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id
from aletheia_forensis.toolchain.schema import TOOLCHAIN_MANIFEST_SCHEMA_VERSION
from aletheia_forensis.toolchain.platform import platform_fingerprint


def _tool_sort_key(t: Dict[str, Any]) -> Tuple[str, str, str, str]:
    # Deterministic ordering for tools list
    return (
        str(t.get("name", "")),
        str(t.get("version_string", "")),
        str(t.get("binary_hash", "")),
        str(t.get("config_hash", "")) if t.get("config_hash") is not None else "",
    )


def toolchain_manifest_core_for_id(
    *,
    policy_snapshot_id: str,
    platform_fp: Dict[str, Any],
    tools: List[Dict[str, Any]],
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Return the deterministic core material for ID derivation.
    IMPORTANT: must EXCLUDE created_utc (and any other nondeterministic fields).
    """
    tools_sorted = sorted((dict(t) for t in tools), key=_tool_sort_key)
    return {
        "schema_version": schema_version,
        "policy_snapshot_id": policy_snapshot_id,
        "platform_fingerprint": platform_fp,
        "tools": tools_sorted,
    }


def build_toolchain_manifest(
    *,
    policy_snapshot_id: str,
    tools: List[Dict[str, Any]],
    platform_fp: Optional[Dict[str, Any]] = None,
    created_utc: Optional[str] = None,
    schema_version: str = TOOLCHAIN_MANIFEST_SCHEMA_VERSION,
) -> Dict[str, Any]:
    """
    Build a ToolchainManifest dict.

    - `created_utc` is allowed nondeterminism (timestamp) and MUST NOT affect ID.
    - tools ordering is normalized deterministically.
    - toolchain_manifest_id is derived from core material using typed payload hashing.
    """
    if platform_fp is None:
        platform_fp = platform_fingerprint()
    if created_utc is None:
        created_utc = datetime.now(timezone.utc).isoformat()

    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=policy_snapshot_id,
        platform_fp=platform_fp,
        tools=tools,
        schema_version=schema_version,
    )
    toolchain_manifest_id = compute_toolchain_manifest_id(core)

    # Persisted artifact includes created_utc and the computed id.
    manifest = dict(core)
    manifest.update(
        {
            "toolchain_manifest_id": toolchain_manifest_id,
            "created_utc": created_utc,
        }
    )
    return manifest
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `aa6b52c6-5237-455c-8d51-2053695c01e3`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n "tools=\[|\"tools\": \[|append\(\{.*\"name\"|binary_hash|version_string|config_hash" src/aletheia_forensis
src/aletheia_forensis/dev_smoke.py
35:        "extractor_binary_hash": "blake3:" + ("1" * 64),
36:        "extractor_binary_hash_method": "manifest_v1",
37:        "extractor_config_hash": "blake3:" + ("2" * 64),
61:        extractor_binary_hash=extractor["extractor_binary_hash"],
62:        extractor_config_hash=extractor["extractor_config_hash"],

src/aletheia_forensis/termination/schemas/DeterminismEnvelopeSchema_1.json
11:    "extractor_binary_hash",
12:    "extractor_config_hash",
29:    "extractor_binary_hash": {
34:    "extractor_config_hash": {

src/aletheia_forensis/termination/determinism.py
31:    extractor_binary_hash: str
32:    extractor_config_hash: str

src/aletheia_forensis/termination/tests/test_undefined_behavior_halts.py
40:            "extractor_binary_hash": "bh",
41:            "extractor_config_hash": "ch",

src/aletheia_forensis/termination/tests/test_scope_exhaustiveness.py
29:            "extractor_binary_hash": "bh",
30:            "extractor_config_hash": "ch",

src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py
13:        extractor_binary_hash="bh",
14:        extractor_config_hash="ch",
45:        _envelope(extractor_binary_hash="bh2"),
46:        _envelope(extractor_config_hash="ch2"),

src/aletheia_forensis/toolchain/schemas/toolchain_manifest.schema.json
41:        "required": ["name", "version_string", "binary_hash"],
44:          "version_string": { "type": "string", "minLength": 1 },
45:          "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
46:          "config_hash": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/termination/tests/test_runtime_enforcement.py
25:        extractor_binary_hash="bh",
26:        extractor_config_hash="ch",

src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json
60:        "extractor_binary_hash",
61:        "extractor_config_hash",
70:        "extractor_binary_hash": { "type": "string", "minLength": 1 },
71:        "extractor_config_hash": { "type": "string", "minLength": 1 },

src/aletheia_forensis/toolchain/build.py
15:        str(t.get("version_string", "")),
16:        str(t.get("binary_hash", "")),
17:        str(t.get("config_hash", "")) if t.get("config_hash") is not None else "",

src/aletheia_forensis/toolchain/validate.py
71:    # tools[].binary_hash and tools[].config_hash patterns are enforced by schema, but keep
79:        bh = t.get("binary_hash")
81:            raise ToolchainManifestValidationError("tools[].binary_hash must be 'blake3:<hex>'")
82:        ch = t.get("config_hash")
84:            raise ToolchainManifestValidationError("tools[].config_hash must be 'blake3:<hex>' or null")

src/aletheia_forensis/runners/quality_snapshot.py
75:                "extractor_binary_hash": ev.get("extractor_binary_hash"),
76:                "extractor_config_hash": ev.get("extractor_config_hash"),

src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py
27:        "extractor_binary_hash": "bh",
28:        "extractor_config_hash": "ch",

src/aletheia_forensis/advisory/tests/test_cli.py
28:        "extractor_binary_hash": "bh",
29:        "extractor_config_hash": "ch",

src/aletheia_forensis/advisory/tests/test_inertness.py
16:            "extractor_binary_hash": "bh",
17:            "extractor_config_hash": "ch",

src/aletheia_forensis/schema/schemas/identity_object.schema.json
171:            "required": ["binary_hash", "config_hash"],
173:              "binary_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
174:              "config_hash": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/advisory/tests/test_language_guard.py
15:        "extractor_binary_hash": "bh",
16:        "extractor_config_hash": "ch",

src/aletheia_forensis/provenance/extractor_config.py
6:from aletheia_forensis.ids.primitives import compute_extractor_config_hash
65:    def config_hash(self) -> str:
70:        return compute_extractor_config_hash(self.to_json_obj())

src/aletheia_forensis/schema/schemas/evidence_object.schema.json
14:    "extractor_binary_hash",
15:    "extractor_config_hash"
41:    "extractor_binary_hash": {
45:    "extractor_config_hash": {

src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py
24:        extractor_binary_hash="bh",
25:        extractor_config_hash="ch",
53:        "extractor_binary_hash": "bh",
54:        "extractor_config_hash": "ch",

src/aletheia_forensis/provenance/extractor_provenance.py
35:        "extractor_binary_hash": "blake3:<hex>",
36:        "extractor_binary_hash_method": "executable_bytes|manifest_v1|wheel_bytes",
37:        "extractor_config_hash": "blake3:<hex>"
42:    extractor_binary_hash: str
43:    extractor_binary_hash_method: BinaryHashMethod
44:    extractor_config_hash: str
50:            "extractor_binary_hash": self.extractor_binary_hash,
51:            "extractor_binary_hash_method": self.extractor_binary_hash_method,
52:            "extractor_config_hash": self.extractor_config_hash,
66:            "extractor_binary_hash",
67:            "extractor_binary_hash_method",
68:            "extractor_config_hash",
79:        bh = obj["extractor_binary_hash"]
81:            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")
83:        method = obj["extractor_binary_hash_method"]
85:            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")
87:        ch = obj["extractor_config_hash"]
89:            raise ExtractorProvenanceError("extractor_config_hash must be 'blake3:<hex>'")
97:            extractor_binary_hash=obj["extractor_binary_hash"],
98:            extractor_binary_hash_method=obj["extractor_binary_hash_method"],
99:            extractor_config_hash=obj["extractor_config_hash"],
107:        extractor_binary_hash: str,
108:        extractor_binary_hash_method: BinaryHashMethod,
115:        - extractor_config_hash derived from ExtractorConfig object
123:        if not (isinstance(extractor_binary_hash, str) and extractor_binary_hash.startswith("blake3:")):
124:            raise ExtractorProvenanceError("extractor_binary_hash must be 'blake3:<hex>'")
126:        if extractor_binary_hash_method not in ("executable_bytes", "manifest_v1", "wheel_bytes"):
127:            raise ExtractorProvenanceError("extractor_binary_hash_method is invalid")
132:            extractor_binary_hash=extractor_binary_hash,
133:            extractor_binary_hash_method=extractor_binary_hash_method,
134:            extractor_config_hash=extractor_config.config_hash(),

src/aletheia_forensis/dev_diagnosis_test.py
545:        "extractor_binary_hash": "blake3:" + ("0" * 64),
546:        "extractor_binary_hash_method": "manifest_v1",
547:        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
599:            extractor_binary_hash=extractor["extractor_binary_hash"],
600:            extractor_config_hash=extractor["extractor_config_hash"],

src/aletheia_forensis/advisory/tests/test_advisory_validation.py
22:        "extractor_binary_hash": "bh",
23:        "extractor_config_hash": "ch",

src/aletheia_forensis/evidence/object.py
29:    extractor_binary_hash: str
30:    extractor_config_hash: str
42:            "extractor_binary_hash": self.extractor_binary_hash,
43:            "extractor_config_hash": self.extractor_config_hash,
55:        extractor_binary_hash: str,
56:        extractor_config_hash: str,
65:            "extractor_binary_hash": extractor_binary_hash,
66:            "extractor_config_hash": extractor_config_hash,
79:        extractor_binary_hash: str,
80:        extractor_config_hash: str,
87:            extractor_binary_hash=extractor_binary_hash,
88:            extractor_config_hash=extractor_config_hash,
101:            extractor_binary_hash=extractor_binary_hash,
102:            extractor_config_hash=extractor_config_hash,

src/aletheia_forensis/dev_smoke_quality.py
63:        "extractor_binary_hash": _fake_id("b"),
64:        "extractor_config_hash": _fake_id("c"),

src/aletheia_forensis/advisory/tests/test_cli_contract.py
39:        "extractor_binary_hash": "bh",
40:        "extractor_config_hash": "ch",

src/aletheia_forensis/tests/test_toolchain_manifest_id.py
17:        "tools": [
18:            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},
33:        "tools": [
34:            {"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None},

src/aletheia_forensis/tests/test_primitives.py
7:    compute_extractor_manifest_binary_hash,
28:    mh = compute_extractor_manifest_binary_hash(manifest)

src/aletheia_forensis/evidence/snapshot.py
47:            "extractor_binary_hash",
48:            "extractor_binary_hash_method",
49:            "extractor_config_hash",
60:        _validate_id(e["extractor_binary_hash"], "extractor_binary_hash")
61:        _validate_id(e["extractor_config_hash"], "extractor_config_hash")
63:        method = e["extractor_binary_hash_method"]
65:            raise EvidenceSnapshotError("extractor_binary_hash_method invalid")
72:                "extractor_binary_hash": e["extractor_binary_hash"],
73:                "extractor_binary_hash_method": method,
74:                "extractor_config_hash": e["extractor_config_hash"],

src/aletheia_forensis/tests/test_ids_primitives.py
3:    compute_extractor_config_hash,
4:    compute_extractor_manifest_binary_hash,
20:def test_extractor_config_hash_bytes_protocol():
24:    assert compute_extractor_config_hash(cfg) == expected
31:    assert compute_extractor_manifest_binary_hash(manifest) == expected

src/aletheia_forensis/tests/test_quality_build_min.py
51:        "extractor_binary_hash": "blake3:" + ("b" * 64),
52:        "extractor_config_hash": "blake3:" + ("c" * 64),

src/aletheia_forensis/tests/test_quality_object_schema_v1.py
69:        "extractor_binary_hash": _fake_id("b"),
70:        "extractor_config_hash": _fake_id("c"),

src/aletheia_forensis/ids/primitives.py
54:def compute_extractor_config_hash(config_obj: Any) -> str:
57:      extractor_config_hash = blake3("ExtractorConfig:v1\\n" + canonical_json(config) + "\\n")
78:def compute_executable_binary_hash(exe_path: Path, *, chunk_size: int = 1024 * 1024) -> str:
81:      extractor_binary_hash = blake3(executable_bytes) as "blake3:<hex>"
121:def compute_extractor_manifest_binary_hash(manifest_obj: Any) -> str:
124:      extractor_binary_hash = blake3("ExtractorManifest:v1\\n" + canonical_json(manifest) + "\\n")

src/aletheia_forensis/tests/test_evidence_snapshot_persist_min.py
15:        "extractor_binary_hash": _fake_id("0"),
16:        "extractor_binary_hash_method": "executable_bytes",
17:        "extractor_config_hash": _fake_id("c"),

src/aletheia_forensis/tests/test_identity_object_invariants.py
46:                    "binary_hash": _fake_id("f"),
47:                    "config_hash": _fake_id("0"),

src/aletheia_forensis/tests/test_exstractor_config.py
7:def test_extractor_config_hash_protocol():
14:    assert cfg.config_hash() == expected

src/aletheia_forensis/tests/test_toolchain_manifest_schema_v1.py
21:        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
34:        "tools": [{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("d"), "config_hash": None}],

src/aletheia_forensis/tests/test_extractor_provenance.py
7:def test_extractor_provenance_from_parts_binds_config_hash():
11:        extractor_binary_hash="blake3:" + "0" * 64,
12:        extractor_binary_hash_method="executable_bytes",
15:    assert prov.extractor_config_hash == cfg.config_hash()
23:            extractor_binary_hash="blake3:" + "0" * 64,
24:            extractor_binary_hash_method="executable_bytes",

src/aletheia_forensis/tests/test_identity_object_schema.py
49:                {"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}
92:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
129:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],
166:            "extractors": [{"binary_hash": "blake3:" + "f" * 64, "config_hash": "blake3:" + "0" * 64}],

src/aletheia_forensis/tests/test_evidence_object.py
11:        extractor_binary_hash="blake3:" + ("d" * 64),
12:        extractor_config_hash="blake3:" + ("e" * 64),
19:        extractor_binary_hash="blake3:" + ("d" * 64),
20:        extractor_config_hash="blake3:" + ("e" * 64),
32:        extractor_binary_hash="blake3:" + ("d" * 64),
33:        extractor_config_hash="blake3:" + ("e" * 64),

src/aletheia_forensis/tests/test_identity_object_build.py
43:                    "binary_hash": _fake_id("f"),
44:                    "config_hash": _fake_id("0"),

src/aletheia_forensis/tests/test_toolchain_manifest_persist.py
24:        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],
40:        tools=[{"name": "ffprobe", "version_string": "1", "binary_hash": _fake_id("b"), "config_hash": None}],

src/aletheia_forensis/tests/test_identity_ids.py
85:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
126:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],
149:            "extractors": [{"config_hash": _fake_id("0"), "binary_hash": _fake_id("f")}],
197:            "extractors": [{"binary_hash": _fake_id("f"), "config_hash": _fake_id("0")}],

src/aletheia_forensis/tests/test_quality_compare_build_min.py
14:        "extractor_binary_hash": "blake3:" + ("b" * 64),
15:        "extractor_config_hash": "blake3:" + ("c" * 64),

src/aletheia_forensis/tests/test_evidence_snapshot_min.py
18:        "extractor_binary_hash": _fake_id("0"),
19:        "extractor_binary_hash_method": "executable_bytes",
20:        "extractor_config_hash": _fake_id("c"),
25:        "extractor_binary_hash": _fake_id("1"),
26:        "extractor_binary_hash_method": "executable_bytes",
27:        "extractor_config_hash": _fake_id("c"),
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fd2af105-fc3c-4630-bad1-f95254080f9f`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,220p' src/aletheia_forensis/toolchain/manifest.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e3d78478-e950-4e65-b7dd-1edca1acf545`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && ls -la src/aletheia_forensis/toolchain/manifest.py && python3 - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/toolchain/manifest.py")
print("exists:", p.exists())
print("size:", p.stat().st_size if p.exists() else None)
print("----head----")
print(p.read_text("utf-8")[:400] if p.exists() else "")
PY
-rw-r--r-- 1 deck deck 0 Jan 31 18:26 src/aletheia_forensis/toolchain/manifest.py
exists: True
size: 0
----head----

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7e3ffa13-b8c7-43dc-a3d2-f28d24bd2049`


(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]

m = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

rec = persist_toolchain_manifest(m, repo_root=".")
print(rec["toolchain_manifest_id"])
PY
Traceback (most recent call last):
  File "<stdin>", line 20, in <module>
TypeError: persist_toolchain_manifest() got an unexpected keyword argument 'repo_root'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8d5a7c59-9a66-46b8-9480-5c4f30a6dfee`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,120p' src/aletheia_forensis/toolchain/persist.py
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from aletheia_forensis.util.canonical_json import canonical_json_bytes
from aletheia_forensis.ids.primitives import compute_toolchain_manifest_id

from aletheia_forensis.toolchain.build import toolchain_manifest_core_for_id
from aletheia_forensis.toolchain.validate import validate_toolchain_manifest_strict, ToolchainManifestValidationError


class ToolchainManifestPersistError(RuntimeError):
    code = "TOOLCHAIN_MANIFEST_PERSIST_ERROR"


def persist_toolchain_manifest(
    *,
    root_evidence_dir: Path,
    toolchain_manifest: Dict[str, Any],
) -> Path:
    """
    Write-once, idempotent persistence.

    - Validates strict schema
    - Recomputes deterministic ID from core material (excluding created_utc)
    - Requires stored toolchain_manifest_id matches recomputed ID
    - Stores as canonical JSON bytes under:
        evidence_store/objects/blake3/<toolchain_manifest_id>.json
    - If file exists:
        - same bytes => OK (idempotent)
        - different bytes => HARD FAIL (collision)
    """
    validate_toolchain_manifest_strict(toolchain_manifest)

    # Build deterministic core for ID recomputation; exclude created_utc and id itself.
    core = toolchain_manifest_core_for_id(
        policy_snapshot_id=toolchain_manifest["policy_snapshot_id"],
        platform_fp=toolchain_manifest["platform_fingerprint"],
        tools=toolchain_manifest["tools"],
        schema_version=toolchain_manifest["schema_version"],
    )
    recomputed = compute_toolchain_manifest_id(core)
    claimed = toolchain_manifest["toolchain_manifest_id"]
    if recomputed != claimed:
        raise ToolchainManifestPersistError(
            f"Determinism mismatch: recomputed id {recomputed} != claimed id {claimed}"
        )

    payload_bytes = canonical_json_bytes(toolchain_manifest)

    out_dir = Path(root_evidence_dir) / "objects" / "blake3"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{claimed}.json"

    if out_path.exists():
        existing = out_path.read_bytes()
        if existing == payload_bytes:
            return out_path
        raise ToolchainManifestPersistError(
            f"Collision: {out_path} exists with different bytes for id {claimed}"
        )

    # Atomic-ish: write temp then rename.
    tmp = out_path.with_suffix(out_path.suffix + ".tmp")
    tmp.write_bytes(payload_bytes)
    tmp.replace(out_path)
    return out_path
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f56d5deb-c8f9-4a4e-94f3-4c5179f1902e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path

from aletheia_forensis.toolchain.build import build_toolchain_manifest
from aletheia_forensis.toolchain.persist import persist_toolchain_manifest

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"

tools = [
    {
        "name": "ffprobe",
        "version_string": "unknown",
        "binary_hash": "blake3:" + ("0" * 64),
        "config_hash": None,
    }
]

m = build_toolchain_manifest(
    policy_snapshot_id=policy_snapshot_id,
    tools=tools,
)

p = persist_toolchain_manifest(
    root_evidence_dir=Path("evidence_store"),
    toolchain_manifest=m,
)

print(m["toolchain_manifest_id"])
print(p.as_posix())
PY
blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5
evidence_store/objects/blake3/blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `976bd412-4dfb-48a0-ae91-30af535391ef`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root . \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5
{
  "schema_version": "CorrectionPlanSchema:1",
  "policy_snapshot_id": "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
  "evidence_snapshot_ids": [
    "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
  ],
  "toolchain_manifest_id": "blake3:236156508e24f8ecac9f5dc924fb972005c47cd03f98f9aba4c48d99405d26a5",
  "created_timestamp_utc": "2026-02-11T01:24:38Z",
  "dry_run_only": true,
  "requires_subsystem5_approval": true,
  "reversibility_statement": "NO_OP_NO_TIER1_DUPLICATES_DETECTED",
  "plan_items": [
    {
      "action_type": "MARK_REDUNDANT",
      "target_file_id": "blake3:0000000000000000000000000000000000000000000000000000000000000000",
      "justification": {
        "duplicate_object_ids": [],
        "mislabel_object_ids": [],
        "evidence_ids": [
          "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"
        ]
      },
      "preconditions": [
        "NO_DUPLICATES_DETECTED"
      ],
      "reversal_recipe": "REVERSE_BY_RESTORING_PREVIOUS_PATH_AND_NAME",
      "collision_check": {
        "performed": false,
        "collision_detected": false,
        "details": "NOT_PERFORMED_DRY_RUN_ONLY"
      },
      "item_id": "blake3:b19623ed9e3e64faf470519bb76f46ab2ef2509a56d41cc7dbc71a98d5bc02e2"
    }
  ],
  "stop_state": "RESOLVED",
  "plan_hash": "blake3:e41d6e75f91031e646d3a509e4b68c86b7d32ac75a3976b69021d7116f5e63b2",
  "plan_id": "blake3:e41d6e75f91031e646d3a509e4b68c86b7d32ac75a3976b69021d7116f5e63b2"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f1d76a9b-d9b7-4c06-9bc1-74ea53e6db38`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations
import json
from pathlib import Path
from collections import Counter

root = Path("evidence_store/objects/blake3")
paths = sorted([p for p in root.rglob("*.json") if p.is_file()], key=lambda p: p.as_posix())

def is_probable_evidence(o: object) -> bool:
    if not isinstance(o, dict):
        return False
    if "evidence_object_id" not in o:
        return False
    if "evidence_snapshot_id" not in o:
        return False
    if ("file_hash" not in o) and ("file_id" not in o):
        return False
    return True

snap = Counter()
examples = []
total_json = 0
total_evidence = 0

for p in paths:
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    total_json += 1
    if is_probable_evidence(o):
        total_evidence += 1
        sid = o.get("evidence_snapshot_id")
        snap[str(sid)] += 1
        if len(examples) < 8:
            examples.append((p.as_posix(), o.get("evidence_object_id"), o.get("file_hash") or o.get("file_id"), sid))

print("total_json_files:", total_json)
print("probable_evidence_objects:", total_evidence)
print("snapshot_id_counts:")
for k, v in snap.most_common():
    print(" ", k, v)
print("examples:")
for e in examples:
    print(" ", e)
PY
total_json_files: 32
probable_evidence_objects: 18
snapshot_id_counts:
  blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436 3
  blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 3
  blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3 3
  blake3:e566097dbeebf1cbe834e60990190e3a12db7d16ce4ae40df7e73864e1d2837b 3
  blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc 2
  blake3:7d7f35587217c007f95d4d4820ef2872ad6fd547e80d9e8b354106e00e9473f2 2
  blake3:61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589 1
  blake3:477853680ca78942677f1a439ab7d3c0f644e979f0c49380e962f28b545724fa 1
examples:
  ('evidence_store/objects/blake3/bl/blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2.json', 'blake3:1927386a0c423e055cdacd70a09328ea955c31dc7a73fba1e31bf1805790e2e2', 'blake3:04a78e20b8d9ee3e8aee300a07163f3526216f247bd4695aff00cd50eb16b0ec', 'blake3:919f58f8949963193dc0f1936171dbfefea2cf28b7db3205096e959193ef9436')
  ('evidence_store/objects/blake3/bl/blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811.json', 'blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811', 'blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f', 'blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954')
  ('evidence_store/objects/blake3/bl/blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8.json', 'blake3:3a7681dac5b023ab9e293ec8fa77489bfcdc3731de71ec23353a141b65ea49a8', 'blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619', 'blake3:61132980b808f3dd1fed305bb4c3d598997f5537d62adcecc74ef9fbd50a3589')
  ('evidence_store/objects/blake3/bl/blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6.json', 'blake3:3c7aadc0659bdc0b14a79c54666a5043e0c28174084a099ac427dce7127bb8a6', 'blake3:66ad295f01295668dd8f2f89c252846eddeefbf6e369e25c9654bc9e0cbc4619', 'blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3')
  ('evidence_store/objects/blake3/bl/blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a.json', 'blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a', 'blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8', 'blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954')
  ('evidence_store/objects/blake3/bl/blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f.json', 'blake3:52f79c3bc2cc261a25948a7130d24fbd49cf217f1a0f8aa9e4ab0c41ed1f160f', 'blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f', 'blake3:566ed231ddd57c356a50b3d367d03cb2a800d470655319df3f206824f2d439cc')
  ('evidence_store/objects/blake3/bl/blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9.json', 'blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9', 'blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59', 'blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954')
  ('evidence_store/objects/blake3/bl/blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b.json', 'blake3:5c43b1bb446c948f46a9116687e3ed228ebaed5a8f1697fd14cb7d3840f1129b', 'blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59', 'blake3:cb8bbfdacadfbe91e16fda15ee70b431009b52f05b4d3e0da95e30306c0c00a3')
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `cca671e9-fd68-4fff-85e7-d72d691eccd5`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
    build_duplicate_clusters,
    ClusterBuildPolicy,
    TIER_1,
    STATE_DUP,
)
from aletheia_forensis.dupe_mislabel.correction_plan import (
    build_correction_plan,
    PlanItemInput,
    ACTION_MARK_REDUNDANT,
)


_HEX = "0123456789abcdef"


def _fake_id(seed: str) -> str:
    """
    Schemas require ^blake3:[0-9a-f]{64}$.
    Deterministically map arbitrary seed strings onto hex-only ids.
    """
    idx = sum(ord(c) for c in seed) % 16
    ch = _HEX[idx]
    return "blake3:" + (ch * 64)


def test_integration_clusters_then_correction_plan_deterministic_under_reordering():
    policy_snapshot_id = _fake_id("policy")
    toolchain_manifest_id = _fake_id("toolchain")
    evidence_snapshot_id = _fake_id("evidence")

    a = _fake_id("a")
    b = _fake_id("b")

    dup_edge = {
        "duplicate_object_id": _fake_id("d"),
        "tier": TIER_1,
        "state": STATE_DUP,
        "files": {"file_a_id": a, "file_b_id": b},
    }

    clusters_1 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[dup_edge],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )
    clusters_2 = build_duplicate_clusters(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_id=evidence_snapshot_id,
        toolchain_manifest_id=toolchain_manifest_id,
        duplicate_objects=[{**dup_edge, "files": {"file_a_id": b, "file_b_id": a}}],
        policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
    )

    assert len(clusters_1) == 1
    assert len(clusters_2) == 1

    c1 = clusters_1[0]
    c2 = clusters_2[0]

    # Deterministic cluster identity irrespective of endpoint order.
    assert c1["duplicate_cluster_id"] == c2["duplicate_cluster_id"]
    assert c1["files"] == c2["files"]

    plan_items = [
        PlanItemInput(
            action_type=ACTION_MARK_REDUNDANT,
            target_file_id=b,
            duplicate_object_ids=[dup_edge["duplicate_object_id"]],
            evidence_ids=[evidence_snapshot_id],
        )
    ]

    plan_1 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )
    plan_2 = build_correction_plan(
        policy_snapshot_id=policy_snapshot_id,
        evidence_snapshot_ids=[evidence_snapshot_id],
        toolchain_manifest_id=toolchain_manifest_id,
        plan_items=plan_items,
        reversibility_statement="DRY_RUN_ONLY_REVERSIBLE",
        dry_run_only=True,
        requires_subsystem5_approval=True,
    )

    # plan_id == plan_hash, both deterministic from timestamp-free canonical core
    assert plan_1["plan_id"] == plan_1["plan_hash"]
    assert plan_2["plan_id"] == plan_2["plan_hash"]
    assert plan_1["plan_hash"] == plan_2["plan_hash"]

    assert plan_1["dry_run_only"] is True
    assert plan_1["requires_subsystem5_approval"] is True
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1e09600e-df26-4c29-beb3-aef912cb5539`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/canonical.py
from __future__ import annotations

import json
from typing import Any


class CanonicalizationError(ValueError):
    pass


def canonical_json_bytes(obj: Any) -> bytes:
    """
    Deterministically serialize an object to canonical JSON bytes.

    Rules:
    - dict keys sorted
    - no insignificant whitespace
    - UTF-8 encoding
    - list order preserved
    - no NaN / Infinity allowed
    """
    try:
        text = json.dumps(
            obj,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as e:
        raise CanonicalizationError(f"Object not canonicalizable: {e}") from e

    return text.encode("utf-8")
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1bf0c6b6-10b1-4654-92c6-7ecd770b2f5a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,260p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from aletheia_forensis.schema.validate import validate_schema_strict

from .ids import blake3_id_from_obj


# ─────────────────────────────────────────────
# Locked enums (as strings)
# ─────────────────────────────────────────────

TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_LOW = "LOW"
CONF_NONE = "NONE"

SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"


# ─────────────────────────────────────────────
# Requirement labels (design does not define strings; labels must be stable)
# ─────────────────────────────────────────────

REQ_T1_HASH_A = "REQ_TIER1_FILE_HASH_A_PRESENT"
REQ_T1_HASH_B = "REQ_TIER1_FILE_HASH_B_PRESENT"

REQ_T2_VHASH_A = "REQ_TIER2_VIDEO_HASH_A_PRESENT"
REQ_T2_VHASH_B = "REQ_TIER2_VIDEO_HASH_B_PRESENT"
REQ_T2_AHASH_A = "REQ_TIER2_AUDIO_HASH_A_PRESENT"
REQ_T2_AHASH_B = "REQ_TIER2_AUDIO_HASH_B_PRESENT"

REQ_T3_ID_RESOLVED = "REQ_TIER3_IDENTITY_RESOLVED_BOTH"
REQ_T3_SAME_CANON = "REQ_TIER3_SAME_CANONICAL_IDENTITY"
REQ_T3_NO_CONFLICT = "REQ_TIER3_NO_AUTHORITATIVE_CONFLICTS"
REQ_T3_RUNTIME_TOL = "REQ_TIER3_RUNTIME_WITHIN_TOLERANCE"
REQ_T3_SIGNALS = "REQ_TIER3_INDEPENDENT_SIGNALS_MET"


# ─────────────────────────────────────────────
# Tier 3 input contract (no heuristics; caller provides policy-evaluated booleans)
# ─────────────────────────────────────────────

@dataclass(frozen=True)
class Tier3Inputs:
    """
    Tier 3 requires ALL of:
      - identity stop-state = RESOLVED for both files
      - same canonical identity (title/year/cut)
      - no authoritative conflicts
      - runtime within policy-defined tolerance
      - N independent local signals (policy-defined), from distinct classes

    This builder does NOT invent those signals or policies.
    It only consumes already-evaluated booleans.
    """
    identity_resolved_both: bool
    same_canonical_identity: bool
    no_authoritative_conflicts: bool
    runtime_within_tolerance: bool
    independent_signals_met: bool


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def derive_identity_scope(
    *,
    identity_object_id: Optional[str],
    cut_descriptor_id: Optional[str],
    policy_lineage_compatible: bool,
) -> Tuple[Optional[str], str, List[str]]:
    """
    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
    Only valid when:
      - policy_lineage_compatible is true
      - identity_object_id present
      - cut_descriptor_id present
    Otherwise identity_scope_key is None and status indicates why.

    Returns:
      (identity_scope_key, identity_scope_status, blockers)
    """
    blockers: List[str] = []

    if not policy_lineage_compatible:
        return None, SCOPE_INV_POL, ["POLICY_LINEAGE_INCOMPATIBLE"]

    if identity_object_id is None or not isinstance(identity_object_id, str) or not identity_object_id:
        return None, SCOPE_INV_ID, ["IDENTITY_OBJECT_ID_MISSING_OR_INVALID"]

    if cut_descriptor_id is None or not isinstance(cut_descriptor_id, str) or not cut_descriptor_id:
        return None, SCOPE_INV_CUT, ["CUT_DESCRIPTOR_ID_MISSING_OR_INVALID"]

    # Deterministic scope key derivation.
    identity_scope_key = blake3_id_from_obj(
        {"identity_object_id": identity_object_id, "cut_descriptor_id": cut_descriptor_id}
    )
    return identity_scope_key, SCOPE_VALID, blockers


def build_duplicate_object(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    file_a_id: str,
    file_b_id: str,
    tier: str,
    file_hash_a: Optional[str] = None,
    file_hash_b: Optional[str] = None,
    video_stream_hash_a: Optional[str] = None,
    video_stream_hash_b: Optional[str] = None,
    audio_stream_hash_a: Optional[str] = None,
    audio_stream_hash_b: Optional[str] = None,
    tier3: Optional[Tier3Inputs] = None,
    identity_stop_state_a: str = "UNKNOWN",
    identity_stop_state_b: str = "UNKNOWN",
    identity_object_id: Optional[str] = None,
    cut_descriptor_id: Optional[str] = None,
    policy_lineage_compatible: bool = True,
    evidence_ids: Optional[Sequence[str]] = None,
) -> Dict[str, Any]:
    """
    Deterministically build a DuplicateObject artifact.

    This builder:
      - consumes authoritative-derived signals from upstream subsystems
      - enforces the locked Tier 1/2/3 requirement logic
      - outputs a schema-valid DuplicateObjectSchema:1 payload
    """
    # Normalize file ordering for determinism.
    fa, fb = sorted([str(file_a_id), str(file_b_id)])

    satisfied: List[str] = []
    missing: List[str] = []
    failed: List[str] = []
    blockers: List[str] = []
    ev_ids = sorted({str(x) for x in (evidence_ids or []) if isinstance(x, str) and x})

    # Scope derivation is deterministic and optional.
    identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
        identity_object_id=identity_object_id,
        cut_descriptor_id=cut_descriptor_id,
        policy_lineage_compatible=policy_lineage_compatible,
    )
    blockers.extend(scope_blockers)

    # Requirement evaluation by tier.
    state = STATE_UNK
    confidence = CONF_NONE

    if tier == TIER_1:
        # Need file hashes present for both.
        if not file_hash_a:
            missing.append(REQ_T1_HASH_A)
        else:
            satisfied.append(REQ_T1_HASH_A)

        if not file_hash_b:
            missing.append(REQ_T1_HASH_B)
        else:
            satisfied.append(REQ_T1_HASH_B)

        if not missing:
            if str(file_hash_a) == str(file_hash_b):
                state = STATE_DUP
                confidence = CONF_HIGH
            else:
                state = STATE_NOT
                confidence = CONF_HIGH

    elif tier == TIER_2:
        # Need both video and audio stream hashes.
        if not video_stream_hash_a:
            missing.append(REQ_T2_VHASH_A)
        else:
            satisfied.append(REQ_T2_VHASH_A)

        if not video_stream_hash_b:
            missing.append(REQ_T2_VHASH_B)
        else:
            satisfied.append(REQ_T2_VHASH_B)

        if not audio_stream_hash_a:
            missing.append(REQ_T2_AHASH_A)
        else:
            satisfied.append(REQ_T2_AHASH_A)

        if not audio_stream_hash_b:
            missing.append(REQ_T2_AHASH_B)
        else:
            satisfied.append(REQ_T2_AHASH_B)

        if not missing:
            if str(video_stream_hash_a) == str(video_stream_hash_b) and str(audio_stream_hash_a) == str(audio_stream_hash_b):
                state = STATE_DUP
                confidence = CONF_HIGH
            else:
                state = STATE_NOT
                confidence = CONF_HIGH

    elif tier == TIER_3:
        # Tier 3 requires caller-provided policy-evaluated booleans.
        if tier3 is None:
            missing.extend(
                [
                    REQ_T3_ID_RESOLVED,
                    REQ_T3_SAME_CANON,
                    REQ_T3_NO_CONFLICT,
                    REQ_T3_RUNTIME_TOL,
                    REQ_T3_SIGNALS,
                ]
            )
        else:
            if tier3.identity_resolved_both:
                satisfied.append(REQ_T3_ID_RESOLVED)
            else:
                failed.append(REQ_T3_ID_RESOLVED)

            if tier3.same_canonical_identity:
                satisfied.append(REQ_T3_SAME_CANON)
            else:
                failed.append(REQ_T3_SAME_CANON)

            if tier3.no_authoritative_conflicts:
                satisfied.append(REQ_T3_NO_CONFLICT)
            else:
                failed.append(REQ_T3_NO_CONFLICT)

            if tier3.runtime_within_tolerance:
                satisfied.append(REQ_T3_RUNTIME_TOL)
            else:
                failed.append(REQ_T3_RUNTIME_TOL)

            if tier3.independent_signals_met:
                satisfied.append(REQ_T3_SIGNALS)
            else:
                failed.append(REQ_T3_SIGNALS)

            if not failed:
                state = STATE_DUP
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `090d2d39-548d-4d93-97ab-1b2ff92dfaa7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '260,520p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
                state = STATE_DUP
                confidence = CONF_MED
            else:
                # Tier 3 failing any requirement does not imply NOT_DUPLICATE; remain UNKNOWN.
                state = STATE_UNK
                confidence = CONF_NONE

        # Ensure upstream identity stop-states are acknowledged (even though tier3 provides booleans).
        if identity_stop_state_a != STOP_RESOLVED or identity_stop_state_b != STOP_RESOLVED:
            blockers.append("TIER3_IDENTITY_NOT_RESOLVED_UPSTREAM")

    else:
        raise ValueError(f"Unsupported tier: {tier!r}")

    # Stop-state compliance (locked list exists; mapping is deterministic here)
    stop_state = STOP_UNKNOWN if state == STATE_UNK else STOP_RESOLVED

    # Build artifact core (exclude timestamp from ID material to preserve determinism)
    core_for_id = {
        "schema_version": "DuplicateObjectSchema:1",
        "policy_snapshot_id": policy_snapshot_id,
        "evidence_snapshot_id": evidence_snapshot_id,
        "toolchain_manifest_id": toolchain_manifest_id,
        "files": {"file_a_id": fa, "file_b_id": fb},
        "tier": tier,
        "state": state,
        "requirements": {"satisfied": satisfied, "missing": missing, "failed": failed},
        "evidence_ids": ev_ids,
        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},
        "blockers": blockers,
        "confidence": confidence,
        "stop_state": stop_state,
    }

    duplicate_object_id = blake3_id_from_obj(core_for_id)

    obj: Dict[str, Any] = dict(core_for_id)
    obj["duplicate_object_id"] = duplicate_object_id
    obj["evaluation_timestamp_utc"] = _now_utc_iso()

    # Schema validate (explicit schema key)
    validate_schema_strict("duplicate_object", obj)
    return obj
(deck@steamdeck aletheia-forensis)$ 
