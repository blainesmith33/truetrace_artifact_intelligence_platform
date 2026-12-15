# Source and explicit validation decision

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `cb87ace6-6f19-4e70-ae7a-28ead42f127c`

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

    # operator schema store
    "operator_scope": ("aletheia_forensis.operator.schemas", "OperatorScopeSchema_1.json"),
    "doctor_report": ("aletheia_forensis.operator.schemas", "DoctorReportSchema_1.json"),
    "operator_run": ("aletheia_forensis.operator.schemas", "OperatorRunSchema_1.json"),
}

_SUPPORTED_VERSIONS: Dict[str, Set[str]] = {
    "evidence_object": {"1.0"},
    "evidence_gap": {"1.0"},
    "file_location_index": {"1.0"},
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

it does NOT exist

---

## Source user message `cbb720f7-ac26-44d2-bd72-03f35cea372d`

✅ Best move: eliminate validate_artifact and call validate_schema_strict with an explicit schema key at each call site

Reason: validate_artifact is ambiguous (what does it infer? schema_version? extra invariants?). In your repo, explicit schema selection + hard-fail is the governance-consistent path. It also avoids introducing yet another “convenience wrapper” that can drift.

What to do (decision rule)

Run this first:

rg -n --hidden --no-ignore-vcs "validate_artifact\(" src/aletheia_forensis

If results are few (common case)

Replace each usage with:

validate_schema_strict("<schema_key>", artifact_dict)


Where <schema_key> matches your schema store key (e.g. "duplicate_cluster", "duplicate_object", "correction_plan", "mislabel_object", etc.).

This is clean, deterministic, and removes the missing symbol entirely.

If results are many (spread across modules)

Then it can be worth adding one wrapper—but only if you can define it unambiguously with a stable signature matching existing call sites. Most likely that means:

validate_artifact(obj: Dict[str, Any]) -> None that reads schema_version and dispatches to a known schema.

Not validate_artifact(schema_key, obj) unless every call site already passes schema_key.

Given what you pasted earlier (a call like validate_artifact(c) inside duplicate_cluster.py), Option 1 as written in chat 9g (schema_key: str, artifact: ...) does NOT match your call sites, so implementing that would just push the error elsewhere.

Concrete recommendation for your current situation

Because your codebase already has validate_schema_strict, and because your grep shows the schemas are already organized by subsystem keys, do this:

Do not implement validate_artifact(schema_key, artifact) (wrong signature for existing calls).

Replace validate_artifact(x) calls with validate_schema_strict("<known_key>", x).

---

## Source user message `b51a1d71-e897-4b11-acdf-e8f3202edb5f`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n --hidden --no-ignore-vcs "validate_artifact\(" src/aletheia_forensis
src/aletheia_forensis/tests/test_dupe_mislabel_validate_strict.py
19:        validate_artifact({"x": 1})
27:        validate_artifact({"schema_version": "NopeSchema:999"})
63:    validate_artifact(obj)  # MUST NOT raise

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
9:        validate_artifact({"schema_version": "DuplicateClusterSchema:1"})
31:        validate_artifact(obj)
36:        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
28:        validate_artifact({"schema_version": "DuplicateClusterSchema:999"})
31:        validate_artifact({"schema_version": "CorrectionPlanSchema:999"})
34:        validate_artifact({"schema_version": "MislabelObjectSchema:999"})

src/aletheia_forensis/dupe_mislabel/duplicate_object.py
307:    validate_artifact(obj)

src/aletheia_forensis/dupe_mislabel/validate.py
48:def validate_artifact(obj: Dict[str, Any]) -> None:

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
246:    validate_artifact(obj)

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
276:        validate_artifact(obj)
328:                validate_artifact(obj)
350:                validate_artifact(c)
387:            validate_artifact(obj)
419:        validate_artifact(out)

src/aletheia_forensis/dupe_mislabel/persist.py
43:    validate_artifact(correction_plan)
63:            validate_artifact(existing)

src/aletheia_forensis/dupe_mislabel/correction_plan.py
156:    validate_artifact(obj)
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `82ff5504-dda0-4f90-bf6f-c505a231e668`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_schema_validate_tripwire.py \
  src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
...                                                                                                          [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8936c635-c5e3-4241-8e01-94d9d5643ad7`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '1,80p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
sed -n '280,340p' src/aletheia_forensis/dupe_mislabel/duplicate_object.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .ids import blake3_id_from_obj
from .validate import validate_artifact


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

    # Schema validate
    validate_artifact(obj)
    return obj
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `350e7c7e-db32-420d-9aff-1e5ab7d1653c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_object.py
......                                                                                                       [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `353de25c-a406-4435-9503-5c7cf9e91b49`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '1,120p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
sed -n '240,460p' src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from .validate import validate_artifact
from .ids import blake3_id_from_obj

# Tier enums (must match DuplicateObject)
TIER_1 = "TIER_1_BYTE_IDENTICAL"
TIER_2 = "TIER_2_STREAM_IDENTICAL"
TIER_3 = "TIER_3_CONTENT_EQUIVALENT"

STATE_DUP = "DUPLICATE"
STATE_NOT = "NOT_DUPLICATE"
STATE_UNK = "UNKNOWN"

# Cluster enums (locked)
CLUSTER_CONFIRMED = "DUPLICATE_CLUSTER_CONFIRMED"
CLUSTER_POSSIBLE = "DUPLICATE_CLUSTER_POSSIBLE"
CLUSTER_UNKNOWN = "UNKNOWN"

BASIS_T1 = "TIER_1_ALL"
BASIS_T2 = "TIER_2_ALL"
BASIS_T3 = "TIER_3_SUPPORTED"
BASIS_MIXED = "MIXED"

# Identity scope status (must match schema)
SCOPE_VALID = "SCOPE_VALID"
SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"

STOP_RESOLVED = "RESOLVED"
STOP_UNKNOWN = "UNKNOWN"

CONF_HIGH = "HIGH"
CONF_MED = "MEDIUM"
CONF_NONE = "NONE"


def _now_utc_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _sorted_pair(a: str, b: str) -> Tuple[str, str]:
    return (a, b) if a <= b else (b, a)


class _DSU:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}
        self.rank: dict[str, int] = {}

    def add(self, x: str) -> None:
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

    def find(self, x: str) -> str:
        self.add(x)
        p = self.parent[x]
        if p != x:
            self.parent[x] = self.find(p)
        return self.parent[x]

    def union(self, a: str, b: str) -> None:
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1

    def groups(self) -> dict[str, List[str]]:
        out: dict[str, List[str]] = {}
        for x in list(self.parent.keys()):
            r = self.find(x)
            out.setdefault(r, []).append(x)
        for k in out:
            out[k].sort()
        return out


@dataclass(frozen=True)
class ClusterBuildPolicy:
    """
    Policy inputs needed for locked behavior.
    - Tier 3 transitivity is forbidden unless explicitly allowed.
    """
    allow_tier3_transitivity: bool = False


def build_duplicate_clusters(
    *,
    policy_snapshot_id: str,
    evidence_snapshot_id: str,
    toolchain_manifest_id: str,
    duplicate_objects: Sequence[Dict[str, Any]],
    policy: ClusterBuildPolicy,
) -> List[Dict[str, Any]]:
    """
    Deterministically construct DuplicateClusters from DuplicateObject edges.

    Strategy:
    1) Build confirmed components using DUPLICATE edges from Tier 1 and Tier 2 (Tier 2+).
       - Tier 1 strictly transitive.
       - Tier 2 transitive when all edges are Tier 2+ (Tier 1 counts as Tier 2+).
    2) Handle Tier 3 edges:
       - If allow_tier3_transitivity: Tier 3 DUPLICATE edges also union components.
       - Else: Tier 3 edges can:
         a) augment an existing confirmed component if both endpoints are inside it (basis becomes MIXED)
         b) propose a POSSIBLE cluster bridging two confirmed components (basis=TIER_3_SUPPORTED)
         c) if identity scope invalid on the Tier 3 edge: emit UNKNOWN pair-cluster with blockers
    3) Conflicts/contradictions: any NOT_DUPLICATE (Tier 1/2/3) between members of a cluster ⇒ cluster UNKNOWN.

            "basis": basis,
            "supporting_duplicate_object_ids": supporting_ids,
            "missing_requirements": missing_reqs,
            "failed_requirements": failed_reqs,
            "blockers": blockers,
            "confidence": confidence,
            "stop_state": stop_state,
        }
        if notes is not None:
            core["notes"] = notes
        return core

    # Build confirmed clusters from base groups (size>=2)
    # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
    for root, members in base_groups.items():
        if len(members) < 2:
            continue
        tiers = base_support_tiers[root]
        basis = _basis_for_tiers(tiers)
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids[root],
            missing_reqs=[],
            failed_reqs=[],
            blockers=[],
            confidence=CONF_HIGH,
            stop_state=STOP_RESOLVED,
        )
        cluster_id = blake3_id_from_obj(core)
        obj = dict(core)
        obj["duplicate_cluster_id"] = cluster_id
        obj["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(obj)
        clusters.append(obj)

    # Index confirmed clusters by root for augmentation
    root_to_cluster_idx: dict[str, int] = {}
    for i, c in enumerate(clusters):
        if c["cluster_state"] != CLUSTER_CONFIRMED:
            continue
        # Use first file to find root
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Process Tier 3 edges when transitivity is NOT allowed:
    # - augment confirmed clusters when endpoints already inside
    # - propose bridge clusters when endpoints in different confirmed clusters
    # - invalid scope => UNKNOWN pair-cluster
    if not policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") != TIER_3:
                continue

            fa = e["files"]["file_a_id"]
            fb = e["files"]["file_b_id"]
            a, b = _sorted_pair(fa, fb)
            ra = file_to_root.get(a)
            rb = file_to_root.get(b)

            scope = e.get("identity_scope", {})
            scope_key = scope.get("identity_scope_key")
            scope_status = scope.get("identity_scope_status")

            doid = str(e.get("duplicate_object_id"))

            # Invalid scope => UNKNOWN pair-cluster with blockers
            if scope_status != SCOPE_VALID:
                core = _cluster_core(
                    identity_scope_key=None,
                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
                    files=[a, b],
                    cluster_state=CLUSTER_UNKNOWN,
                    basis=BASIS_T3,
                    supporting_ids=[doid],
                    missing_reqs=[],
                    failed_reqs=[],
                    blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
                    confidence=CONF_NONE,
                    stop_state=STOP_UNKNOWN,
                )
                cluster_id = blake3_id_from_obj(core)
                obj = dict(core)
                obj["duplicate_cluster_id"] = cluster_id
                obj["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(obj)
                clusters.append(obj)
                continue

            # If both endpoints are in the same confirmed cluster, augment it (basis becomes MIXED)
            if ra is not None and rb is not None and ra == rb and ra in root_to_cluster_idx:
                idx = root_to_cluster_idx[ra]
                c = clusters[idx]
                # add supporting id deterministically
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED
                # note: identity_scope remains None for base confirmed cluster
                # Recompute ID deterministically? NO: IDs must be deterministic from content.
                # Therefore we must rebuild the object deterministically.
                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                # keep timestamp updated to now (non-deterministic allowed by design)
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridging two different base groups => POSSIBLE cluster
            if ra is None or rb is None:
                continue
            if ra == rb:
                continue

            # Only bridge confirmed base clusters; if either side is singleton, still allowed
            left = base_groups.get(ra, [a])
            right = base_groups.get(rb, [b])
            merged_files = sorted(set(left) | set(right))

            supporting: Set[str] = set()
            supporting |= set(base_support_ids.get(ra, []))
            supporting |= set(base_support_ids.get(rb, []))
            supporting.add(doid)

            core = _cluster_core(
                identity_scope_key=str(scope_key) if scope_key is not None else None,
                identity_scope_status=SCOPE_VALID,
                files=merged_files,
                cluster_state=CLUSTER_POSSIBLE,
                basis=BASIS_T3,
                supporting_ids=sorted(supporting),
                missing_reqs=[],
                failed_reqs=[],
                blockers=[],
                confidence=CONF_MED,
                stop_state=STOP_RESOLVED,
                notes=None,
            )
            cluster_id = blake3_id_from_obj(core)
            obj = dict(core)
            obj["duplicate_cluster_id"] = cluster_id
            obj["evaluation_timestamp_utc"] = _now_utc_iso()
            validate_artifact(obj)
            clusters.append(obj)

    # Conflict/contradiction detection:
    # If a cluster contains both endpoints of a NOT_DUPLICATE edge, cluster becomes UNKNOWN.
    # Deterministic: we mutate by rebuilding core and re-hashing.
    not_pairs = {(a, b): doid for (a, b, doid) in not_edges}

    def _apply_conflict_rules(c: Dict[str, Any]) -> Dict[str, Any]:
        files = c["files"]
        file_set = set(files)
        conflict_support: List[str] = []
        for (a, b), doid in not_pairs.items():
            if a in file_set and b in file_set:
                conflict_support.append(doid)

        if not conflict_support:
            return c

        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
        core["cluster_state"] = CLUSTER_UNKNOWN
        core["confidence"] = CONF_NONE
        core["stop_state"] = STOP_UNKNOWN
        blockers = list(core.get("blockers", []))
        blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
        core["blockers"] = sorted(set(blockers))
        # keep supporting ids unchanged (they explain how we got here)

        new_id = blake3_id_from_obj(core)
        out = dict(core)
        out["duplicate_cluster_id"] = new_id
        out["evaluation_timestamp_utc"] = _now_utc_iso()
        validate_artifact(out)
        return out

    clusters = [_apply_conflict_rules(c) for c in clusters]

    # Final deterministic order
    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
    return clusters

__all__ = [
    "ClusterBuildPolicy",
    "build_duplicate_clusters",
    # public enums/constants used by callers/tests
    "TIER_1", "TIER_2", "TIER_3",
    "STATE_DUP", "STATE_NOT", "STATE_UNK",
    "CLUSTER_CONFIRMED", "CLUSTER_POSSIBLE", "CLUSTER_UNKNOWN",
    "BASIS_T1", "BASIS_T2", "BASIS_T3", "BASIS_MIXED",
    "SCOPE_VALID", "SCOPE_INV_ID", "SCOPE_INV_CUT", "SCOPE_INV_POL",
    "STOP_RESOLVED", "STOP_UNKNOWN",
    "CONF_HIGH", "CONF_MED", "CONF_NONE",
]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d71c3be6-d7a3-40ed-8b9f-355ee69f6e8e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
<PASTE THE FULL FILE CONTENT ABOVE>
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

====================================================== ERRORS ======================================================
_______________ ERROR collecting src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py _______________
.venv/lib/python3.13/site-packages/_pytest/python.py:507: in importtestmodule
    mod = import_path(
.venv/lib/python3.13/site-packages/_pytest/pathlib.py:587: in import_path
    importlib.import_module(module_name)
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
.venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:197: in exec_module
    exec(co, module.__dict__)
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:8: in <module>
    from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
E     File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py", line 1
E       <PASTE THE FULL FILE CONTENT ABOVE>
E       ^
E   SyntaxError: invalid syntax
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `5d32cdab-2861-472f-b7cc-c4b7501d3997`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py <<'PY'
<PASTE THE FULL FILE CONTENT ABOVE>
PY

PYTHONPATH=src ./.venv/bin/python -m pytest -q \
  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py

====================================================== ERRORS ======================================================
_______________ ERROR collecting src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py _______________
.venv/lib/python3.13/site-packages/_pytest/python.py:507: in importtestmodule
    mod = import_path(
.venv/lib/python3.13/site-packages/_pytest/pathlib.py:587: in import_path
    importlib.import_module(module_name)
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
.venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:197: in exec_module
    exec(co, module.__dict__)
src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py:8: in <module>
    from aletheia_forensis.dupe_mislabel.duplicate_cluster import (
E     File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py", line 1
E       <PASTE THE FULL FILE CONTENT ABOVE>
E       ^
E   SyntaxError: invalid syntax
============================================= short test summary info ==============================================
ERROR src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.py
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `f11e9626-fde0-46ec-bc84-eafb16163c07`

    def __init__(self) -> None:
        self.parent: dict[str, str] = {}
        self.rank: dict[str, int] = {}

    def add(self, x: str) -> None:
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0

  src/aletheia_forensis/tests/test_dupe_mislabel_duplicate_cluster.pyuster_id", "evaluation_timestamp_utc")}p_utc")}
....                                                                                                         [100%]
(deck@steamdeck aletheia-forensis)$ 
