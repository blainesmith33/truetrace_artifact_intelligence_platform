# Actual quality and duplicate source evidence

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9l. AI Operator _ Library Doctor_698bf80f-12bc-832b-aebe-de7943ac7246.raw.json` (blob `8d77689cb1e0adb2de8c662fd965b2178a3b408b`); Markdown blob `c18f035c710d4db945a8e32af40363b0d8140bfa`. Historical evidence only, not new authorization or runtime certification.

## Source user message `dcf438dc-0b06-498a-99ee-7dc38671adff`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "def main\\(|ArgumentParser\\(|build_correction_plan\\(|mislabel|duplicate_cluster|correction_plan_snapshot" src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 200
src/aletheia_forensis/runners/correction_dry_run.py:56:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/correction_dry_run.py:57:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")
src/aletheia_forensis/runners/quality_snapshot.py:134:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/quality_snapshot.py:135:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:96:def build_mislabel_object(
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:240:    mislabel_object_id = blake3_id_from_obj(core_for_id)
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:243:    obj["mislabel_object_id"] = mislabel_object_id
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:8:from aletheia_forensis.dupe_mislabel.duplicate_object import (
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:12:from aletheia_forensis.dupe_mislabel.correction_plan import (
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:69:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:70:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:100:        plan = build_correction_plan(
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:155:                    mislabel_object_ids=[],
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:163:        plan = build_correction_plan(
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:175:    plan = build_correction_plan(
src/aletheia_forensis/dupe_mislabel/correction_plan.py:45:    mislabel_object_ids: Optional[Sequence[str]] = None
src/aletheia_forensis/dupe_mislabel/correction_plan.py:57:def build_correction_plan(
src/aletheia_forensis/dupe_mislabel/correction_plan.py:101:                "mislabel_object_ids": sorted(set(pi.mislabel_object_ids or [])),
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:107:              "mislabel_object_ids",
src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json:118:              "mislabel_object_ids": {
src/aletheia_forensis/runners/correction_plan_snapshot.py:1:# src/aletheia_forensis/runners/correction_plan_snapshot.py
src/aletheia_forensis/runners/correction_plan_snapshot.py:11:from aletheia_forensis.dupe_mislabel.validate import validate_artifact
src/aletheia_forensis/runners/correction_plan_snapshot.py:24:def persist_correction_plan_snapshot(
src/aletheia_forensis/runners/correction_plan_snapshot.py:40:def load_correction_plan_snapshot(
src/aletheia_forensis/runners/correction_plan_snapshot.py:55:    p = argparse.ArgumentParser(
src/aletheia_forensis/runners/correction_plan_snapshot.py:56:        prog="python -m aletheia_forensis.runners.correction_plan_snapshot",
src/aletheia_forensis/runners/correction_plan_snapshot.py:81:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/runners/correction_plan_snapshot.py:97:            out_path = persist_correction_plan_snapshot(
src/aletheia_forensis/runners/correction_plan_snapshot.py:106:            obj = load_correction_plan_snapshot(
src/aletheia_forensis/dupe_mislabel/persist.py:39:    - schema must validate (dupe_mislabel validator)
src/aletheia_forensis/runners/operator_reports.py:53:    p = argparse.ArgumentParser(
src/aletheia_forensis/runners/operator_reports.py:70:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json:9:    "duplicate_cluster_id",
src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json:29:    "duplicate_cluster_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:57:    IMPORTANT: build_duplicate_clusters is intentionally defensive.
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:130:def build_duplicate_clusters(
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:316:        obj["duplicate_cluster_id"] = cluster_id
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:364:                obj["duplicate_cluster_id"] = cluster_id
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:380:                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:382:                c["duplicate_cluster_id"] = new_id
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:418:            obj["duplicate_cluster_id"] = cluster_id
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:437:        core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:447:        out["duplicate_cluster_id"] = new_id
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:455:    clusters.sort(key=lambda x: x["duplicate_cluster_id"])
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:461:    "build_duplicate_clusters",
src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json:9:    "mislabel_object_id",
src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json:27:    "mislabel_object_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/runners/doctor_report_cli.py:13:    p = argparse.ArgumentParser(
src/aletheia_forensis/runners/doctor_report_cli.py:50:def main(argv: list[str] | None = None) -> int:
src/aletheia_forensis/dupe_mislabel/validate.py:21:    "MislabelObjectSchema:1": "mislabel_object.schema.json",
src/aletheia_forensis/dupe_mislabel/validate.py:22:    "DuplicateClusterSchema:1": "duplicate_cluster.schema.json",
src/aletheia_forensis/dupe_mislabel/validate.py:39:    data = resources.files("aletheia_forensis.dupe_mislabel.schemas").joinpath(fname).read_text(encoding="utf-8")
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `26718d3a-e489-4d77-8c90-bdbcaecc00bc`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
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


def _is_str_id(x: Any) -> bool:
    return isinstance(x, str) and bool(x)


def _maybe_validate_duplicate_object_edge(obj: Dict[str, Any]) -> None:
    """
    IMPORTANT: build_duplicate_clusters is intentionally defensive.

    Tests and integration callers sometimes pass minimal edge dicts without schema_version.
    We ONLY enforce validate_artifact when the caller claims it is a DuplicateObjectSchema:1.
    """
    sv = obj.get("schema_version")
    if sv is None:
        return
    if sv == "DuplicateObjectSchema:1":
        validate_artifact(obj)
        return
    # If a schema_version is present but unknown, treat as invalid input.
    # This is consistent with strict schema gates.
    validate_artifact(obj)  # will hard-fail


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


def _basis_for_tiers(tiers: Set[str]) -> str:
    if tiers.issubset({TIER_1}):
        return BASIS_T1
    if tiers.issubset({TIER_1, TIER_2}):
        return BASIS_T2
    if tiers.issubset({TIER_3}):
        return BASIS_T3
    return BASIS_MIXED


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

    Note: This function is defensive: it ignores edges missing valid file ids without crashing.
    """

    # Normalize and split edges
    dup_edges: List[Dict[str, Any]] = []
    not_edges: List[Tuple[str, str, str]] = []

    for obj in duplicate_objects:
        if not isinstance(obj, dict):
            continue

        # Validate only if schema_version claims a known artifact
        _maybe_validate_duplicate_object_edge(obj)

        files = obj.get("files")
        if not isinstance(files, dict):
            continue
        fa = files.get("file_a_id")
        fb = files.get("file_b_id")
        if not _is_str_id(fa) or not _is_str_id(fb):
            continue

        tier = obj.get("tier")
        state = obj.get("state")
        if tier not in (TIER_1, TIER_2, TIER_3):
            continue
        if state not in (STATE_DUP, STATE_NOT, STATE_UNK):
            continue

        doid = str(obj.get("duplicate_object_id") or "")
        if not doid:
            continue

        a, b = _sorted_pair(str(fa), str(fb))

        if state == STATE_NOT:
            not_edges.append((a, b, doid))
            continue

        if state == STATE_DUP:
            # preserve full edge for Tier3 scope handling, etc.
            dup_edges.append(obj)
            continue

        # STATE_UNK edges do not participate in clustering

    # DSU for base confirmed edges (Tier1/Tier2, and Tier3 if allowed)
    dsu = _DSU()

    def _union_edge(edge: Dict[str, Any]) -> None:
        f = edge["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        dsu.union(a, b)

    # Union Tier 1 & Tier 2 DUP edges
    for e in dup_edges:
        if e.get("tier") in (TIER_1, TIER_2):
            _union_edge(e)

    # Optional Tier 3 transitivity union
    if policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") == TIER_3 and e.get("state") == STATE_DUP:
                _union_edge(e)

    # Build file->root map and group lists
    file_to_root: dict[str, str] = {}
    for e in dup_edges:
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `06b93367-3252-4cd0-b532-bffa2863fc9f`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
from pathlib import Path
import itertools

p = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py")
lines = p.read_text(encoding="utf-8").splitlines()

# Print line numbers where Tier-3 identity scope handling and where clusters are emitted.
needles = [
    "identity",
    "scope",
    "SCOPE_INV",
    "Tier 3",
    "CLUSTER_",
    "duplicate_cluster_id",
    "validate_artifact(",
    "NOT_DUPLICATE",
    "block",
    "STOP_",
]

hits = []
for i, line in enumerate(lines, 1):
    for n in needles:
        if n in line:
            hits.append((i, line))
            break

# Show first 140 hits to keep it readable
for i, line in hits[:140]:
    print(f"{i:4d}: {line}")
PY
  16: STATE_NOT = "NOT_DUPLICATE"
  20: CLUSTER_CONFIRMED = "DUPLICATE_CLUSTER_CONFIRMED"
  21: CLUSTER_POSSIBLE = "DUPLICATE_CLUSTER_POSSIBLE"
  22: CLUSTER_UNKNOWN = "UNKNOWN"
  29: # Identity scope status (must match schema)
  31: SCOPE_INV_ID = "SCOPE_INVALID_IDENTITY_NOT_RESOLVED"
  32: SCOPE_INV_CUT = "SCOPE_INVALID_CUT_UNDEFINED"
  33: SCOPE_INV_POL = "SCOPE_INVALID_POLICY_MISMATCH"
  35: STOP_RESOLVED = "RESOLVED"
  36: STOP_UNKNOWN = "UNKNOWN"
  66:         validate_artifact(obj)
  70:     validate_artifact(obj)  # will hard-fail
 115:     - Tier 3 transitivity is forbidden unless explicitly allowed.
 145:     2) Handle Tier 3 edges:
 146:        - If allow_tier3_transitivity: Tier 3 DUPLICATE edges also union components.
 147:        - Else: Tier 3 edges can:
 150:          c) if identity scope invalid on the Tier 3 edge: emit UNKNOWN pair-cluster with blockers
 151:     3) Conflicts/contradictions: any NOT_DUPLICATE (Tier 1/2/3) between members of a cluster ⇒ cluster UNKNOWN.
 193:             # preserve full edge for Tier3 scope handling, etc.
 212:     # Optional Tier 3 transitivity union
 260:         identity_scope_key: Optional[str],
 261:         identity_scope_status: str,
 268:         blockers: List[str],
 278:             "identity_scope_key": identity_scope_key,
 279:             "identity_scope_status": identity_scope_status,
 286:             "blockers": blockers,
 295:     # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
 302:             identity_scope_key=None,
 303:             identity_scope_status=SCOPE_VALID,
 305:             cluster_state=CLUSTER_CONFIRMED,
 310:             blockers=[],
 312:             stop_state=STOP_RESOLVED,
 316:         obj["duplicate_cluster_id"] = cluster_id
 318:         validate_artifact(obj)
 324:         if c["cluster_state"] != CLUSTER_CONFIRMED:
 329:     # Process Tier 3 edges when transitivity is NOT allowed
 341:             scope = e.get("identity_scope", {})
 342:             scope_key = scope.get("identity_scope_key")
 343:             scope_status = scope.get("identity_scope_status")
 347:             # Invalid scope => UNKNOWN pair-cluster with blockers
 348:             if scope_status != SCOPE_VALID:
 350:                     identity_scope_key=None,
 351:                     identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
 353:                     cluster_state=CLUSTER_UNKNOWN,
 358:                     blockers=["BLOCKER_SCOPE_INVALID_FOR_TIER3"],
 360:                     stop_state=STOP_UNKNOWN,
 364:                 obj["duplicate_cluster_id"] = cluster_id
 366:                 validate_artifact(obj)
 380:                 core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
 382:                 c["duplicate_cluster_id"] = new_id
 384:                 validate_artifact(c)
 403:                 identity_scope_key=str(scope_key) if scope_key is not None else None,
 404:                 identity_scope_status=SCOPE_VALID,
 406:                 cluster_state=CLUSTER_POSSIBLE,
 411:                 blockers=[],
 413:                 stop_state=STOP_RESOLVED,
 418:             obj["duplicate_cluster_id"] = cluster_id
 420:             validate_artifact(obj)
 437:         core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
 438:         core["cluster_state"] = CLUSTER_UNKNOWN
 440:         core["stop_state"] = STOP_UNKNOWN
 441:         blockers = list(core.get("blockers", []))
 442:         blockers.append("BLOCKER_CONTRADICTION_NOT_DUPLICATE_EDGE")
 443:         core["blockers"] = sorted(set(blockers))
 447:         out["duplicate_cluster_id"] = new_id
 449:         validate_artifact(out)
 455:     clusters.sort(key=lambda x: x["duplicate_cluster_id"])
 465:     "CLUSTER_CONFIRMED", "CLUSTER_POSSIBLE", "CLUSTER_UNKNOWN",
 467:     "SCOPE_VALID", "SCOPE_INV_ID", "SCOPE_INV_CUT", "SCOPE_INV_POL",
 468:     "STOP_RESOLVED", "STOP_UNKNOWN",
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8d5926ad-a888-4eb7-8953-90c85e0440a6`

(deck@steamdeck aletheia-forensis)$ sed -n '220,520p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
    for e in dup_edges:
        f = e["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        file_to_root[a] = dsu.find(a)
        file_to_root[b] = dsu.find(b)

    base_groups = dsu.groups()

    # Support tracking per base root
    base_support_ids: dict[str, List[str]] = {}
    base_support_tiers: dict[str, Set[str]] = {}

    for e in dup_edges:
        if e.get("state") != STATE_DUP:
            continue
        tier = str(e.get("tier"))
        if tier not in (TIER_1, TIER_2, TIER_3):
            continue

        f = e["files"]
        a, b = _sorted_pair(f["file_a_id"], f["file_b_id"])
        ra = file_to_root.get(a)
        rb = file_to_root.get(b)
        if ra is None or rb is None or ra != rb:
            continue

        rid = ra
        doid = str(e.get("duplicate_object_id"))
        base_support_ids.setdefault(rid, [])
        if doid not in base_support_ids[rid]:
            base_support_ids[rid].append(doid)
        base_support_tiers.setdefault(rid, set()).add(tier)

    for rid in base_support_ids:
        base_support_ids[rid].sort()

    clusters: List[Dict[str, Any]] = []

    def _cluster_core(
        *,
        identity_scope_key: Optional[str],
        identity_scope_status: str,
        files: List[str],
        cluster_state: str,
        basis: str,
        supporting_ids: List[str],
        missing_reqs: List[str],
        failed_reqs: List[str],
        blockers: List[str],
        confidence: str,
        stop_state: str,
        notes: Optional[str] = None,
    ) -> Dict[str, Any]:
        core: Dict[str, Any] = {
            "schema_version": "DuplicateClusterSchema:1",
            "policy_snapshot_id": policy_snapshot_id,
            "evidence_snapshot_id": evidence_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "identity_scope_key": identity_scope_key,
            "identity_scope_status": identity_scope_status,
            "files": files,
            "cluster_state": cluster_state,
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
        tiers = base_support_tiers.get(root, set())
        basis = _basis_for_tiers(tiers) if tiers else BASIS_T1
        core = _cluster_core(
            identity_scope_key=None,
            identity_scope_status=SCOPE_VALID,
            files=members,
            cluster_state=CLUSTER_CONFIRMED,
            basis=basis,
            supporting_ids=base_support_ids.get(root, []),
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
        f0 = c["files"][0]
        root_to_cluster_idx[file_to_root[f0]] = i

    # Process Tier 3 edges when transitivity is NOT allowed
    if not policy.allow_tier3_transitivity:
        for e in dup_edges:
            if e.get("tier") != TIER_3 or e.get("state") != STATE_DUP:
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
                s = set(c["supporting_duplicate_object_ids"])
                if doid not in s:
                    c["supporting_duplicate_object_ids"] = sorted(list(s | {doid}))
                if c["basis"] in (BASIS_T1, BASIS_T2):
                    c["basis"] = BASIS_MIXED

                core = {k: v for k, v in c.items() if k not in ("duplicate_cluster_id", "evaluation_timestamp_utc")}
                new_id = blake3_id_from_obj(core)
                c["duplicate_cluster_id"] = new_id
                c["evaluation_timestamp_utc"] = _now_utc_iso()
                validate_artifact(c)
                continue

            # Bridging two different base groups => POSSIBLE cluster
            if ra is None or rb is None:
                continue
            if ra == rb:
                continue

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

    # Conflict/contradiction detection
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

## Source user message `5125704a-a4eb-4015-9e41-fe23ee1de259`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "build_duplicate_object\\(|build_duplicate_clusters\\(|build_mislabel_object\\(|def build_.*duplicate|def .*snapshot" src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/runners | head -n 200
src/aletheia_forensis/dupe_mislabel/duplicate_object.py:120:def build_duplicate_object(
src/aletheia_forensis/runners/quality_snapshot.py:11:def run_quality_snapshot(
src/aletheia_forensis/runners/quality_snapshot.py:111:def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
src/aletheia_forensis/runners/quality_snapshot.py:116:def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
src/aletheia_forensis/runners/dupe_mislabel_snapshot.py:128:                dup = build_duplicate_object(
src/aletheia_forensis/dupe_mislabel/mislabel_object.py:96:def build_mislabel_object(
src/aletheia_forensis/runners/correction_plan_snapshot.py:24:def persist_correction_plan_snapshot(
src/aletheia_forensis/runners/correction_plan_snapshot.py:40:def load_correction_plan_snapshot(
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:130:def build_duplicate_clusters(
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `abc40643-14b2-4d7b-b1b6-eb0e7f927a47`

(deck@steamdeck aletheia-forensis)$ sed -n '1,220p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py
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

(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `2b541eae-3db0-451b-91e7-ef8aa5498446`

(deck@steamdeck aletheia-forensis)$ sed -n '220,520p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_object.py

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

---

## Source user message `75d928cd-f32e-4517-875e-37680d7b6340`

(deck@steamdeck aletheia-forensis)$ sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import argparse
import inspect
import json
import sys


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    CRITICAL: This runner stays permissive for dev harnesses/tests.
    It adapts to the current build_quality_object signature instead of enforcing
    a single strict input shape.

    - If build_quality_object only accepts (policy_snapshot, evidence_object) (legacy),
      we call it that way (this is what test_quality_snapshot_runner monkeypatches).
    - If it requires the newer explicit-id/determinism args, we provide them from
      dict-like EvidenceObjects and dict-like PolicySnapshot records.
    """
    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
    from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore

    sig = inspect.signature(build_quality_object)
    params = set(sig.parameters.keys())

    out: List[Path] = []

    for ev in evidence_objects:
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        needs_new = any(
            k in params
            for k in (
                "evidence_object_id",
                "evidence_snapshot_id",
                "policy_snapshot_id",
                "determinism_envelope",
            )
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError(
                    "quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id"
                )
            policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
            if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
                raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")

            if not isinstance(ev, dict):
                raise ValueError("quality.build.build_quality_object requires dict evidence_object with ids")

            evidence_object_id = ev.get("evidence_object_id")
            evidence_snapshot_id = ev.get("evidence_snapshot_id")
            if not isinstance(evidence_object_id, str) or not evidence_object_id:
                raise ValueError("evidence_object missing/invalid 'evidence_object_id'")
            if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
                raise ValueError("evidence_object missing/invalid 'evidence_snapshot_id'")

            determinism_envelope: Dict[str, Any] = {
                "file_hash": ev.get("file_hash"),
                "extractor_binary_hash": ev.get("extractor_binary_hash"),
                "extractor_config_hash": ev.get("extractor_config_hash"),
                "schema_version": QUALITY_SCHEMA_VERSION,
                "policy_snapshot_id": policy_snapshot_id,
                "evidence_snapshot_id": evidence_snapshot_id,
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            }

            if "evidence_object_id" in params:
                kwargs["evidence_object_id"] = evidence_object_id
            if "evidence_snapshot_id" in params:
                kwargs["evidence_snapshot_id"] = evidence_snapshot_id
            if "policy_snapshot_id" in params:
                kwargs["policy_snapshot_id"] = policy_snapshot_id
            if "determinism_envelope" in params:
                kwargs["determinism_envelope"] = determinism_envelope

        qo = build_quality_object(**kwargs)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)

    return out


def _id_to_filename(x: str) -> str:
    return x.replace(":", "_")


def _load_json(path: Path) -> dict:
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"Expected JSON object at {path}")
    return obj


def _policy_snapshot_path(repo_root: Path, policy_snapshot_id: str) -> Path:
    hexv = policy_snapshot_id.split(":", 1)[1]
    return repo_root / "config" / "policies" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _evidence_snapshot_path(repo_root: Path, evidence_snapshot_id: str) -> Path:
    hexv = evidence_snapshot_id.split(":", 1)[1]
    return repo_root / "evidence_store" / "snapshots" / "blake3" / f"blake3_{hexv}.json"


def _iter_evidence_objects(repo_root: Path) -> Iterable[dict]:
    root = repo_root / "evidence_store" / "objects" / "blake3"
    if not root.exists():
        return []
    for p in root.rglob("*.json"):
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(obj, dict):
            yield obj


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")
    ap.add_argument("root_evidence_dir", help="Target root directory for persisted QualityObjects")
    ap.add_argument("--repo-root", required=True, help="Repo root containing config/ and evidence_store/")
    ap.add_argument("--policy-snapshot-id", required=True, help="Policy snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--evidence-snapshot-id", required=True, help="Evidence snapshot id (e.g. blake3:<hex>)")
    ap.add_argument("--print-paths", action="store_true", help="Print persisted paths (one per line)")
    args = ap.parse_args(argv)

    repo_root = Path(args.repo_root)
    out_root = Path(args.root_evidence_dir)

    policy_snapshot_id = args.policy_snapshot_id
    evidence_snapshot_id = args.evidence_snapshot_id

    try:
        policy_path = _policy_snapshot_path(repo_root, policy_snapshot_id)
        snap_path = _evidence_snapshot_path(repo_root, evidence_snapshot_id)

        policy_record = _load_json(policy_path)
        snap_record = _load_json(snap_path)

        # Sanity check: enforce requested IDs match file contents
        if policy_record.get("policy_snapshot_id") != policy_snapshot_id:
            raise ValueError("policy snapshot id mismatch (file content does not match requested id)")
        if snap_record.get("evidence_snapshot_id") != evidence_snapshot_id:
            raise ValueError("evidence snapshot id mismatch (file content does not match requested id)")

        # EvidenceSnapshotSchema:1 has: files: [{file_id, byte_size}, ...]
        files = snap_record.get("files")
        if not isinstance(files, list):
            raise ValueError("evidence snapshot missing/invalid 'files' list")
        file_hashes = set()
        for f in files:
            if isinstance(f, dict):
                fid = f.get("file_id")
                if isinstance(fid, str) and fid:
                    file_hashes.add(fid)

        if not file_hashes:
            raise ValueError("evidence snapshot has no file_ids")

        matched: list[dict] = []
        for ev in _iter_evidence_objects(repo_root):
            if ev.get("object_type") != "EvidenceObject":
                continue
            if ev.get("evidence_snapshot_id") != evidence_snapshot_id:
                continue
            if ev.get("file_hash") not in file_hashes:
                continue
            matched.append(ev)

        if not matched:
            raise ValueError("No matching EvidenceObjects found for evidence_snapshot_id + file set")

        out_paths = run_quality_snapshot(
            root_evidence_dir=out_root,
            policy_snapshot=policy_record,
            evidence_objects=matched,
        )

        if args.print_paths:
            for p in out_paths:
                print(str(p))

        return 0
    except Exception as e:
        print(f"QUALITY_SNAPSHOT_ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bf64041b-7f38-4b01-bd1b-62be8a8da2c0`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3d977757-15f4-4f51-8bd5-c1b27273088c`

deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 86%]
.................                                                                                            [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7438b6a7-d2c3-4cb9-8994-250ca50faa4d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis pipeline \
  --repo-root /home/deck/ai-computer-diagnostician/aletheia-forensis \
  --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 \
  --evidence-snapshot-id blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954 \
  --toolchain-manifest-id blake3:fc9f1301c02960bbe06ddbcc980c065ce616af41d7b07a158d9b9e51eb7d342d
{
  "dry_run_report_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_2fd7ea0cb84a209ba369e73cb22eaf166a019bc1b94105f2f7f0e4af14a9b827.json",
  "plan_id": "blake3:1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0",
  "plan_path": "/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0.json"
}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e4118650-5d4b-4f7a-b352-12728cc3820e`

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
import json
from pathlib import Path

plan_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0.json")
dry_path  = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/reports/correction_dry_run/blake3/blake3_2fd7ea0cb84a209ba369e73cb22eaf166a019bc1b94105f2f7f0e4af14a9b827.json")

plan = json.loads(plan_path.read_text(encoding="utf-8"))
dry  = json.loads(dry_path.read_text(encoding="utf-8"))

print("PLAN:")
print("  plan_id:", plan.get("plan_id"))
pis = plan.get("plan_items") or []
print("  plan_items_len:", len(pis))
if pis:
    # show first few items deterministically
    for i, it in enumerate(pis[:10], 1):
        print(f"  item{i}: action_type={it.get('action_type')} target_file_id={it.get('target_file_id')} dup_ids={len(it.get('duplicate_object_ids') or [])}")

print("\nDRY RUN:")
print("  artifact_id:", dry.get("artifact_id"))
print("  stop_state:", dry.get("stop_state"))
print("  approval_request_allowed:", dry.get("approval_request_allowed"))
wh = dry.get("would_happen") or []
print("  would_happen_len:", len(wh))
for i, a in enumerate(wh[:10], 1):
    print(f"  act{i}: action={a.get('action')} notes={a.get('notes')} reversible={a.get('reversible')} targets={len(a.get('target_ids') or [])}")
PY
PLAN:
  plan_id: blake3:1eb7a3dee12c9e35de08f5d92d48c89a25c7a11c99fec44ba83e763ddee5c0f0
  plan_items_len: 0

DRY RUN:
  artifact_id: blake3:2fd7ea0cb84a209ba369e73cb22eaf166a019bc1b94105f2f7f0e4af14a9b827
  stop_state: RESOLVED
  approval_request_allowed: False
  would_happen_len: 1
  act1: action=NO_OP notes=NO_VALID_PLAN_ITEMS reversible=True targets=1
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e277efab-77ab-48ed-a997-59dfa6afedc4`

I'm adding two identical hashes to the test folder.

(deck@steamdeck aletheia-forensis)$ python3 - <<'PY'
import json
from collections import Counter
from pathlib import Path

repo_root = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
evidence_snapshot_id = "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954"

root = repo_root / "evidence_store" / "objects" / "blake3"

v_keys = ("video_stream_hash", "video_hash", "vhash", "stream_hash_video")
a_keys = ("audio_stream_hash", "audio_hash", "ahash", "stream_hash_audio")

objs = []
for p in sorted(root.rglob("*.json"), key=lambda p: p.as_posix()):
    try:
        o = json.loads(p.read_text("utf-8"))
    except Exception:
        continue
    if not isinstance(o, dict):
        continue
    if o.get("object_type") not in (None, "EvidenceObject"):
        continue
    if o.get("evidence_snapshot_id") != evidence_snapshot_id:
        continue
    if "evidence_object_id" not in o:
        continue
    objs.append(o)

def first_present(d, keys):
    for k in keys:
        v = d.get(k)
        if isinstance(v, str) and v:
            return k, v
    return None, None

file_hashes = []
has_file_hash = 0
has_any_v = 0
has_any_a = 0
has_both_va = 0

present_keys = Counter()

for o in objs:
    for k in o.keys():
        present_keys[k] += 1

    fh = o.get("file_hash")
    if isinstance(fh, str) and fh:
        has_file_hash += 1
        file_hashes.append(fh)

    vk, vv = first_present(o, v_keys)
    ak, av = first_present(o, a_keys)

    if vk:
        has_any_v += 1
    if ak:
        has_any_a += 1
    if vk and ak:
        has_both_va += 1

PY  print(f"  {k}: {c}").most_common(40):CTS (top 40):")am hash field names.a)eys)
EVIDENCE OBJECT AUDIT
  matched_evidence_objects: 3
  have_file_hash: 3
  have_any_video_stream_hash_candidate: 0 candidates= ('video_stream_hash', 'video_hash', 'vhash', 'stream_hash_video')
  have_any_audio_stream_hash_candidate: 0 candidates= ('audio_stream_hash', 'audio_hash', 'ahash', 'stream_hash_audio')
  have_both_video_and_audio_candidates (Tier2 eligible): 0
  tier1_duplicate_file_hashes_found: 0

TOP KEYS PRESENT IN EVIDENCEOBJECTS (top 40):
  evidence_object_id: 3
  evidence_snapshot_id: 3
  extractor_binary_hash: 3
  extractor_config_hash: 3
  file_hash: 3
  file_size: 3
  object_type: 3
  policy_snapshot_id: 3
  schema_version: 3
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `569e534c-f743-4c06-b7b0-aa53c3e5f4aa`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "EvidenceSnapshot|evidence_snapshot_id|snapshot.*evidence|build_evidence|persist_evidence|evidence_store/snapshots" src/aletheia_forensis | head -n 200
src/aletheia_forensis/dev_smoke.py:8:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
src/aletheia_forensis/dev_smoke.py:10:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
src/aletheia_forensis/dev_smoke.py:11:from aletheia_forensis.evidence.gap import EvidenceGap, persist_evidence_gap_immutable
src/aletheia_forensis/dev_smoke.py:31:    # 2) EvidenceSnapshot (minimal, no probes)
src/aletheia_forensis/dev_smoke.py:42:    snap1 = persist_evidence_snapshot(
src/aletheia_forensis/dev_smoke.py:48:    snap2 = persist_evidence_snapshot(
src/aletheia_forensis/dev_smoke.py:54:    assert snap1["evidence_snapshot_id"] == snap2["evidence_snapshot_id"]
src/aletheia_forensis/dev_smoke.py:58:        evidence_snapshot_id=snap1["evidence_snapshot_id"],
src/aletheia_forensis/dev_smoke.py:65:    p1 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
src/aletheia_forensis/dev_smoke.py:66:    p2 = persist_evidence_object_immutable(evidence_store_root=root_evidence_dir, obj=ev_obj)
src/aletheia_forensis/dev_smoke.py:71:        evidence_snapshot_id=snap1["evidence_snapshot_id"],
src/aletheia_forensis/dev_smoke.py:75:    g1 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
src/aletheia_forensis/dev_smoke.py:76:    g2 = persist_evidence_gap_immutable(evidence_store_root=root_evidence_dir, gap=gap)
src/aletheia_forensis/dev_smoke.py:81:    print("evidence_snapshot_id:", snap1["evidence_snapshot_id"])
src/aletheia_forensis/dev_diagnosis_test.py:16:from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
src/aletheia_forensis/dev_diagnosis_test.py:17:from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
src/aletheia_forensis/dev_diagnosis_test.py:377:    evidence_snapshot_id: str,
src/aletheia_forensis/dev_diagnosis_test.py:480:                    "authoritative_refs": [evidence_snapshot_id],
src/aletheia_forensis/dev_diagnosis_test.py:489:            "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/dev_diagnosis_test.py:512:        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects and run operator diagnostics.",
src/aletheia_forensis/dev_diagnosis_test.py:565:    # 4) EvidenceSnapshot
src/aletheia_forensis/dev_diagnosis_test.py:566:    snap = persist_evidence_snapshot(
src/aletheia_forensis/dev_diagnosis_test.py:596:            evidence_snapshot_id=snap["evidence_snapshot_id"],
src/aletheia_forensis/dev_diagnosis_test.py:604:        persist_evidence_object_immutable(
src/aletheia_forensis/dev_diagnosis_test.py:681:    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
src/aletheia_forensis/dev_diagnosis_test.py:706:        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
src/aletheia_forensis/dev_diagnosis_test.py:713:        evidence_snapshot_id=snap["evidence_snapshot_id"],
src/aletheia_forensis/cli.py:90:def _run_pipeline(*, repo_root: Path, policy_snapshot_id: str, evidence_snapshot_id: str, toolchain_manifest_id: str) -> int:
src/aletheia_forensis/cli.py:106:                evidence_snapshot_id,
src/aletheia_forensis/cli.py:177:            evidence_snapshot_id=str(ns.evidence_snapshot_id),
src/aletheia_forensis/advisory/post_run.py:46:    evidence_snapshot_id: str,
src/aletheia_forensis/advisory/post_run.py:72:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/advisory/ids.py:27:    - evidence_snapshot_id
src/aletheia_forensis/advisory/ids.py:38:        "evidence_snapshot_id": packet["evidence_snapshot_id"],
src/aletheia_forensis/termination/determinism.py:37:    evidence_snapshot_id: str
src/aletheia_forensis/termination/claims.py:46:    evidence_snapshot_id: str
src/aletheia_forensis/safety/ids.py:18:    - evidence_snapshot_id
src/aletheia_forensis/termination/tests/test_undefined_behavior_halts.py:36:        "evidence_snapshot_id": "e1",
src/aletheia_forensis/termination/tests/test_undefined_behavior_halts.py:44:            "evidence_snapshot_id": "e1",
src/aletheia_forensis/quality/build.py:16:    evidence_snapshot_id: str,
src/aletheia_forensis/quality/build.py:47:        evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/termination/tests/test_scope_exhaustiveness.py:25:        "evidence_snapshot_id": "e1",
src/aletheia_forensis/termination/tests/test_scope_exhaustiveness.py:33:            "evidence_snapshot_id": "e1",
src/aletheia_forensis/advisory/object.py:31:    def evidence_snapshot_id(self) -> str:
src/aletheia_forensis/advisory/object.py:32:        return self._data["evidence_snapshot_id"]
src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py:17:        evidence_snapshot_id="e1",
src/aletheia_forensis/termination/tests/test_determinism_envelope_binding.py:49:        _envelope(evidence_snapshot_id="e2"),
src/aletheia_forensis/quality/compare_build.py:36:        evidence_snapshot_id=left.evidence_snapshot_id,
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py:29:        evidence_snapshot_id="e1",
src/aletheia_forensis/termination/tests/test_runtime_enforcement.py:44:        evidence_snapshot_id="e1",
src/aletheia_forensis/quality/object.py:31:        evidence_snapshot_id: str,
src/aletheia_forensis/quality/object.py:48:        self.evidence_snapshot_id = evidence_snapshot_id
src/aletheia_forensis/quality/object.py:69:            "evidence_snapshot_id": self.evidence_snapshot_id,
src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json:14:    "evidence_snapshot_id",
src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json:52:    "evidence_snapshot_id": { "type": "string", "minLength": 1 },
src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json:64:        "evidence_snapshot_id",
src/aletheia_forensis/advisory/schemas/AdvisoryPacketSchema_1.json:87:        "evidence_snapshot_id": { "type": "string", "minLength": 1 },
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:34:        "evidence_snapshot_id": evidence_id,
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:45:            evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:60:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:76:            evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:94:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_retrieval_binding_enforcement.py:118:            evidence_snapshot_id="e1",
src/aletheia_forensis/quality/quality_object_schema_v1.json:21:    "evidence_snapshot_id": {
src/aletheia_forensis/quality/quality_object_schema_v1.json:71:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json:10:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/cut_descriptor.schema.json:31:    "evidence_snapshot_id": {
src/aletheia_forensis/advisory/tests/test_cli.py:35:        "evidence_snapshot_id": "e1",
src/aletheia_forensis/advisory/tests/test_cli.py:86:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_cli.py:100:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_inertness.py:11:        "evidence_snapshot_id": "E1",
src/aletheia_forensis/advisory/tests/test_inertness.py:23:            "evidence_snapshot_id": "E1",
src/aletheia_forensis/advisory/tests/test_language_guard.py:22:        "evidence_snapshot_id": "E1",
src/aletheia_forensis/advisory/tests/test_language_guard.py:45:            evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_language_guard.py:71:        evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:28:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:39:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:60:        "evidence_snapshot_id": "e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:76:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:87:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:113:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_run_library_with_advisory_inertness.py:123:        evidence_snapshot_id="e1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:29:        "evidence_snapshot_id": evidence_id,
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:46:    The packet binds to evidence_snapshot_id/policy_snapshot_id, and the determinism envelope
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:53:            evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:70:        evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:85:            evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:104:        evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:120:            expected_evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:137:        evidence_snapshot_id="E1",
src/aletheia_forensis/advisory/tests/test_advisory_validation.py:149:            evidence_snapshot_id="E1",
src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/RejectionRecordSchema_1.json:23:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/advisory/tests/test_cli_contract.py:46:        "evidence_snapshot_id": "e1",
src/aletheia_forensis/advisory/tests/test_cli_contract.py:64:        evidence_snapshot_id="e1",
src/aletheia_forensis/schema/schemas/identity_object.schema.json:12:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/identity_object.schema.json:48:    "evidence_snapshot_id": {
src/aletheia_forensis/schema/schemas/identity_object.schema.json:51:      "description": "Immutable snapshot binding for all authoritative evidence referenced."
src/aletheia_forensis/schema/schemas/identity_object.schema.json:160:        "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/identity_object.schema.json:185:        "evidence_snapshot_id": { "type": "string", "pattern": "^blake3:[0-9a-f]{64}$" },
src/aletheia_forensis/termination/schemas/ClaimSchema_1.json:14:    "evidence_snapshot_id",
src/aletheia_forensis/termination/schemas/ClaimSchema_1.json:47:    "evidence_snapshot_id": {
src/aletheia_forensis/termination/schemas/DeterminismEnvelopeSchema_1.json:15:    "evidence_snapshot_id"
src/aletheia_forensis/termination/schemas/DeterminismEnvelopeSchema_1.json:49:    "evidence_snapshot_id": {
src/aletheia_forensis/advisory/build.py:62:    evidence_snapshot_id: str,
src/aletheia_forensis/advisory/build.py:94:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/advisory/build.py:109:        expected_evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/advisory/cli.py:208:            expected_evidence_snapshot_id=args.evidence_snapshot_id,
src/aletheia_forensis/advisory/cli.py:234:            expected_evidence_snapshot_id=args.evidence_snapshot_id,
src/aletheia_forensis/advisory/cli.py:266:        dest="evidence_snapshot_id",
src/aletheia_forensis/advisory/cli.py:267:        help="Expected evidence_snapshot_id binding",
src/aletheia_forensis/schema/schemas/evidence_object.schema.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/evidence_object.schema.json:26:    "evidence_snapshot_id": {
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/ApprovalRequestSchema_1.json:24:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/advisory/runner.py:49:        evidence_snapshot_id=authoritative_state["evidence_snapshot_id"],
src/aletheia_forensis/safety/schemas/PlanSchema_1.json:10:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/PlanSchema_1.json:18:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/schema/schemas/evidence_gap.schema.json:12:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/evidence_gap.schema.json:30:    "evidence_snapshot_id": {
src/aletheia_forensis/schema/schemas/file_location_index.schema.json:10:    "evidence_snapshot_id",
src/aletheia_forensis/schema/schemas/file_location_index.schema.json:25:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/StopArtifactSchema_1.json:23:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/dev_smoke_quality.py:61:        "evidence_snapshot_id": _fake_id("e"),
src/aletheia_forensis/dev_smoke_quality.py:70:        evidence_snapshot_id=determinism["evidence_snapshot_id"],
src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/ApprovalRecordSchema_1.json:25:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json:11:    "evidence_snapshot_id",
src/aletheia_forensis/safety/schemas/DryRunReportSchema_1.json:26:    "evidence_snapshot_id": { "type": "string", "minLength": 10 },
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:45:        evidence_snapshot_id=_fake_id("evidence"),
src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:85:        evidence_snapshot_id=_fake_id("evidence"),
src/aletheia_forensis/tests/test_correction_apply.py:22:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:43:        evidence_snapshot_ids=["blake3:" + "b" * 64],
src/aletheia_forensis/tests/test_correction_apply.py:60:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:71:        evidence_snapshot_id="blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:105:        evidence_snapshot_ids=["blake3:" + "b" * 64],
src/aletheia_forensis/tests/test_correction_apply.py:122:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_correction_apply.py:133:        evidence_snapshot_id="blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py:12:        evidence_snapshot_ids=["blake3:" + "b" * 64],
src/aletheia_forensis/tests/test_identity_object_invariants.py:29:        "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_object_invariants.py:52:            "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_object_schema.py:33:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:56:            "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:81:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:95:            "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:118:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:132:            "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:155:        "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_identity_object_schema.py:169:            "evidence_snapshot_id": "blake3:" + "b" * 64,
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:10:        evidence_snapshot_ids=["blake3:" + "b" * 64],
src/aletheia_forensis/tests/test_safety_from_correction_plan.py:31:        evidence_snapshot_id="blake3:" + "b" * 64,
src/aletheia_forensis/safety/from_correction_plan.py:48:    evidence_snapshot_ids = correction_plan.get("evidence_snapshot_ids")
src/aletheia_forensis/safety/from_correction_plan.py:49:    if not isinstance(evidence_snapshot_ids, list) or not evidence_snapshot_ids:
src/aletheia_forensis/safety/from_correction_plan.py:50:        raise ValueError("correction_plan missing/invalid evidence_snapshot_ids")
src/aletheia_forensis/safety/from_correction_plan.py:51:    if len(evidence_snapshot_ids) != 1:
src/aletheia_forensis/safety/from_correction_plan.py:52:        raise ValueError("SafetyDryRunReportSchema:1 requires exactly 1 evidence_snapshot_id")
src/aletheia_forensis/safety/from_correction_plan.py:53:    evidence_snapshot_id = evidence_snapshot_ids[0]
src/aletheia_forensis/safety/from_correction_plan.py:54:    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
src/aletheia_forensis/safety/from_correction_plan.py:55:        raise ValueError("correction_plan invalid evidence_snapshot_id[0]")
src/aletheia_forensis/safety/from_correction_plan.py:102:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/from_correction_plan.py:130:    evidence_snapshot_id: str,
src/aletheia_forensis/safety/from_correction_plan.py:156:                "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/from_correction_plan.py:162:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/from_correction_plan.py:182:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/from_correction_plan.py:198:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:18:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:32:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:48:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:85:        evidence_snapshot_ids=[e2, e1],  # intentionally unsorted
src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py:92:        evidence_snapshot_ids=[e1, e2],
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:72:    evidence_snapshot_id = _fake_id("evidence")
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:121:        evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:136:            evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:146:    evidence_snapshot_id = _fake_id("evidence")
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:174:        evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:188:            evidence_snapshot_id=evidence_snapshot_id,
src/aletheia_forensis/tests/test_identity_ids.py:70:        "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:88:            "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:111:        "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:129:            "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:146:            "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:164:        "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:182:        "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/tests/test_identity_ids.py:200:            "evidence_snapshot_id": _fake_id("b"),
src/aletheia_forensis/safety/build.py:47:    evidence_snapshot_id: str,
src/aletheia_forensis/safety/build.py:61:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/build.py:82:    evidence_snapshot_id: str,
src/aletheia_forensis/safety/build.py:105:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/build.py:123:    evidence_snapshot_id: str,
src/aletheia_forensis/safety/build.py:139:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/safety/build.py:158:    evidence_snapshot_id: str,
src/aletheia_forensis/safety/build.py:179:        "evidence_snapshot_id": evidence_snapshot_id,
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:47:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:66:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:84:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:102:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:120:            evidence_snapshot_ids=[_fake_id("e")],
src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:142:        evidence_snapshot_id=_fake_id("e"),
src/aletheia_forensis/safety/rejection.py:17:    evidence_snapshot_id: str,
(deck@steamdeck aletheia-forensis)$ 
