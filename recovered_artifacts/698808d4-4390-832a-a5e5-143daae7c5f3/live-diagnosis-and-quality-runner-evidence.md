# Live diagnosis and quality integration attempts

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `0452645d-5461-4bd3-820a-d82d5f0638be`

(deck@steamdeck aletheia-forensis)$ ls -la "/run/media/deck"
ls -la "/run/media/deck/20 TB" || true
find "/run/media/deck" -maxdepth 3 -type d -name "movies_test" -print
total 20
drwxr-x---+ 4 root root   80 Feb  9 16:27 .
drwxr-xr-x  3 root root   60 Feb  9 16:18 ..
drwxr-xr-x  4 deck deck 4096 Feb  9 16:31 13db493a-8c30-43d0-bd41-a3e13c974521
drwxr-xr-x  1 root root  140 May 21  2025 rootfs
ls: cannot access '/run/media/deck/20 TB': No such file or directory
find: ‘/run/media/deck/rootfs/etc/openldap’: Input/output error
find: ‘/run/media/deck/rootfs/etc/security’: Input/output error
find: ‘/run/media/deck/rootfs/etc/depmod.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/modprobe.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/default’: Input/output error
find: ‘/run/media/deck/rootfs/etc/pkcs11’: Input/output error
find: ‘/run/media/deck/rootfs/etc/systemd’: Input/output error
find: ‘/run/media/deck/rootfs/etc/ca-certificates’: Input/output error
find: ‘/run/media/deck/rootfs/etc/gnutls’: Input/output error
find: ‘/run/media/deck/rootfs/etc/modules-load.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/tpm2-tss’: Input/output error
find: ‘/run/media/deck/rootfs/etc/debuginfod’: Input/output error
find: ‘/run/media/deck/rootfs/etc/X11’: Input/output error
find: ‘/run/media/deck/rootfs/etc/binfmt.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/credstore’: Input/output error
find: ‘/run/media/deck/rootfs/etc/credstore.encrypted’: Input/output error
find: ‘/run/media/deck/rootfs/etc/cryptsetup-keys.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/kernel’: Input/output error
find: ‘/run/media/deck/rootfs/etc/ssh’: Input/output error
find: ‘/run/media/deck/rootfs/etc/sysctl.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/tmpfiles.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/udev’: Input/output error
find: ‘/run/media/deck/rootfs/etc/xdg’: Input/output error
find: ‘/run/media/deck/rootfs/etc/dconf’: Input/output error
find: ‘/run/media/deck/rootfs/etc/avahi’: Input/output error
find: ‘/run/media/deck/rootfs/etc/pulse’: Input/output error
find: ‘/run/media/deck/rootfs/etc/conf.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/sensors.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/fonts’: Input/output error
find: ‘/run/media/deck/rootfs/etc/rc_keymaps’: Input/output error
find: ‘/run/media/deck/rootfs/etc/libinput’: Input/output error
find: ‘/run/media/deck/rootfs/etc/libblockdev’: Input/output error
find: ‘/run/media/deck/rootfs/etc/polkit-1’: Input/output error
find: ‘/run/media/deck/rootfs/etc/udisks2’: Input/output error
find: ‘/run/media/deck/rootfs/etc/nvme’: Input/output error
find: ‘/run/media/deck/rootfs/etc/flatpak’: Input/output error
find: ‘/run/media/deck/rootfs/etc/sddm.conf.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/firewall’: Input/output error
find: ‘/run/media/deck/rootfs/etc/firewalld’: Input/output error
find: ‘/run/media/deck/rootfs/etc/logrotate.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/fwupd’: Input/output error
find: ‘/run/media/deck/rootfs/etc/pki’: Input/output error
find: ‘/run/media/deck/rootfs/etc/UPower’: Input/output error
find: ‘/run/media/deck/rootfs/etc/gtk-3.0’: Input/output error
find: ‘/run/media/deck/rootfs/etc/bluetooth’: Input/output error
find: ‘/run/media/deck/rootfs/etc/cifs-utils’: Input/output error
find: ‘/run/media/deck/rootfs/etc/containers’: Input/output error
find: ‘/run/media/deck/rootfs/etc/mkinitcpio.conf.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/mkinitcpio.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/grub.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/atomic-update.conf.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/limits.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/steamos-atomupd’: Input/output error
find: ‘/run/media/deck/rootfs/etc/gss’: Input/output error
find: ‘/run/media/deck/rootfs/etc/gssproxy’: Input/output error
find: ‘/run/media/deck/rootfs/etc/exports.d’: Input/output error
find: ‘/run/media/deck/rootfs/etc/cups’: Input/output error
find: ‘/run/media/deck/rootfs/etc/ppp’: Input/output error
find: ‘/run/media/deck/rootfs/etc/ModemManager’: Input/output error
find: ‘/run/media/deck/rootfs/etc/gdb’: Input/output error
find: ‘/run/media/deck/rootfs/etc/chromium’: Input/output error
find: ‘/run/media/deck/rootfs/etc/opt’: Input/output error
find: ‘/run/media/deck/rootfs/etc/wpa_supplicant’: Input/output error
find: ‘/run/media/deck/rootfs/usr/local’: Input/output error
find: ‘/run/media/deck/rootfs/usr/src’: Input/output error
find: ‘/run/media/deck/rootfs/usr/lib32’: Input/output error
find: ‘/run/media/deck/rootfs/usr/man’: Input/output error
find: ‘/run/media/deck/rootfs/root’: Permission denied
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `fa60f93b-b5a7-4420-84a7-f6229aa7c9e3`

I want to run the test on diagnosis_test. the drive wasn't plugged in.

---

## Source user message `4220d4a6-65f1-466c-b200-64cf39edf456`

(deck@steamdeck aletheia-forensis)$ find /run/media/deck -maxdepth 4 -type d -name "diagnosis_test" 2>/dev/null
/run/media/deck/20 TB/diagnosis_test
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `dd3a9000-e745-482c-853d-102c62cb648e`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python \
  -m aletheia_forensis.dev_diagnosis_test \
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

## Source user message `135173d8-719a-44e0-8129-7a25e23f27ce`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python - <<'PY'
import json
from pathlib import Path

p = Path("evidence_store/operator_reports/dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c.json") 
obj = json.loads(p.read_text(encoding="utf-8"))
print("doctor_report_id:", obj.get("doctor_report_id"))
print("evidence_snapshot_id:", obj.get("evidence_snapshot_id"))
print("policy_snapshot_id:", obj.get("policy_snapshot_id"))
print("findings:")
for f in obj.get("findings", []):
    print("-", f.get("finding_code"))
    print("  stop_state:", f.get("stop_state"))
    print("  authoritative_refs:", f.get("authoritative_refs"))
    print("  recommended_action:", f.get("recommended_action"))
PY
doctor_report_id: dr_15822978ce3a4685359c62bd04600c4e0a239ff19855d354fe92408501b24a0c
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
policy_snapshot_id: blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1
findings:
- POSSIBLE_SAME_RUNTIME
  stop_state: UNKNOWN_PENDING
  authoritative_refs: ['blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811', 'blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9']
  recommended_action: RUN_IDENTITY_AND_QUALITY_PIPELINE
- POSSIBLE_EPISODIC_CONTENT
  stop_state: UNKNOWN
  authoritative_refs: ['blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a']
  recommended_action: RUN_IDENTITY_AND_QUALITY_PIPELINE
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `3e4f8ef6-6174-43c4-81a0-58f116712bf6`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

EVIDENCE_STORE = Path("evidence_store").resolve()

policy_snapshot_id = "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1"
evidence_object_ids = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    # Robust: find "<artifact_id>.json" anywhere under the evidence store.
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    if len(matches) > 1:
        # Deterministic pick: shortest path, then lexicographic
        matches.sort(key=lambda p: (len(str(p)), str(p)))
    p = matches[0]
    return json.loads(p.read_text(encoding="utf-8"))

# PolicySnapshot is persisted under repo config, not evidence_store, so search repo root.
repo_root = Path(".").resolve()
policy_matches = list(repo_root.rglob(f"{policy_snapshot_id}.json"))
if not policy_matches:
    raise SystemExit(f"ERROR: could not find PolicySnapshot JSON for {policy_snapshot_id} under {repo_root}")
policy_matches.sort(key=lambda p: (len(str(p)), str(p)))
policy_path = policy_matches[0]
policy_obj = json.loads(policy_path.read_text(encoding="utf-8"))

evidence_objects: List[Dict[str, Any]] = []
for oid in evidence_object_ids:
    evidence_objects.append(load_json_by_id(EVIDENCE_STORE, oid))

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(policy_path))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
ERROR: could not find PolicySnapshot JSON for blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 under /home/deck/ai-computer-diagnostician/aletheia-forensis
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d89bf313-7d09-4a6d-80d0-85694fe580d2`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# Search ONLY the config tree (where persist_policy_snapshot writes) for the policy_snapshot_id string.
rg -n --hidden --no-ignore-vcs "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" config
config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json
1:{"created_utc":"2026-02-03T03:00:15Z","policy":{"expected_probes":[],"notes":"dev_diagnosis_test: /run/media/deck/20 TB/diagnosis_test","policy_snapshot_version":"1.0"},"policy_snapshot_id":"blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1","schema_version":"PolicySnapshotSchema:1"}
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `9bb7e601-de52-40e1-afef-8a4b29b4b05c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

EVIDENCE_STORE = Path("evidence_store").resolve()

policy_path = Path(
    "config/policies/snapshots/blake3/"
    "blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
).resolve()

evidence_object_ids = [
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

policy_obj = json.loads(policy_path.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in evidence_object_ids]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(policy_path))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 32, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 33, in run_quality_snapshot
    qo = build_quality_object(policy_snapshot=policy_snapshot, evidence_object=ev)
TypeError: build_quality_object() missing 4 required keyword-only arguments: 'evidence_object_id', 'evidence_snapshot_id', 'policy_snapshot_id', and 'determinism_envelope'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `71bbbe59-a268-44f5-b5bc-802569d43073`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) show the runner that's calling build_quality_object incorrectly
sed -n '1,200p' src/aletheia_forensis/runners/quality_snapshot.py

# 2) locate and print the build_quality_object definition + signature
rg -n "def build_quality_object" -S src/aletheia_forensis

PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect

# where is build_quality_object coming from?
from aletheia_forensis.quality.object import build_quality_object
print("build_quality_object:", build_quality_object)
print("sig:", inspect.signature(build_quality_object))
print("module:", build_quality_object.__module__)
print("file:", inspect.getsourcefile(build_quality_object))
PY
from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, List


def run_quality_snapshot(
    *,
    root_evidence_dir: Path,
    policy_snapshot: Any,
    evidence_objects: Iterable[Any],
) -> List[Path]:
    """
    Snapshot-level Quality runner (non-authoritative orchestration).

    Inputs:
      - policy_snapshot: authoritative policy object
      - evidence_objects: authoritative EvidenceObjects iterable

    Behavior:
      - builds a QualityObject per EvidenceObject (using existing build function)
      - persists each QualityObject using write-once idempotent persistence
      - returns the list of artifact paths

    This runner makes NO decisions beyond calling locked subsystem logic.
    """

    from aletheia_forensis.quality.build import build_quality_object  # type: ignore
    from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore

    out: List[Path] = []
    for ev in evidence_objects:
        qo = build_quality_object(policy_snapshot=policy_snapshot, evidence_object=ev)
        p = persist_quality_object(root_evidence_dir=root_evidence_dir, quality_object=qo)
        out.append(p)
    return out
src/aletheia_forensis/quality/build.py
12:def build_quality_object(
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
ImportError: cannot import name 'build_quality_object' from 'aletheia_forensis.quality.object' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/object.py)
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `89bf0aa1-dac5-49fc-b8d6-3252115512d1`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# show the builder implementation (enough context)
sed -n '1,220p' src/aletheia_forensis/quality/build.py

# print the live signature from the correct module
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.quality.build import build_quality_object
print("sig:", inspect.signature(build_quality_object))
print("file:", inspect.getsourcefile(build_quality_object))
PY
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
sig: (*, evidence_object: 'Any', evidence_object_id: 'str', evidence_snapshot_id: 'str', policy_snapshot_id: 'str', policy_snapshot: 'Any', prior_pq: 'Optional[PQLevel]' = None, comparison_outcome: 'Optional[ComparisonOutcome]' = None, determinism_envelope: 'Dict[str, Any]') -> 'QualityObject'
file: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `c572e957-331b-473c-a821-ccbcef51071e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
..................FF...........FFFFF......FFF..FFF.......................................................... [ 88%]
.....F........                                                                                               [100%]
===================================================== FAILURES =====================================================
______________________ test_build_duplicate_clusters_deterministic_under_random_permutations _______________________

    def test_build_duplicate_clusters_deterministic_under_random_permutations():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        # Files
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
        d = _fake_id("d")
        e = _fake_id("e")
    
        # We intentionally include:
        # - Tier1 confirmed component (a-b-c)
        # - Tier2 edge that unions into that component (c-d) (still 2+)
        # - Tier3 invalid-scope edge (d-e) => UNKNOWN pair-cluster
        # - Tier3 valid-scope bridge across components (b-e) => POSSIBLE bridge cluster (when transitivity disabled)
        # - NOT_DUPLICATE contradiction inside a confirmed component (a-c) => forces UNKNOWN cluster
        edges = [
            _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
            _edge(_fake_id("bc"), TIER_1, STATE_DUP, b, c),
            _edge(_fake_id("cd_t2"), TIER_2, STATE_DUP, c, d),
    
            _edge(
                _fake_id("de_t3_bad"),
                TIER_3,
                STATE_DUP,
                d,
                e,
                scope_key=None,
                scope_status=SCOPE_INV_ID,
            ),
    
            _edge(
                _fake_id("be_t3_ok"),
                TIER_3,
                STATE_DUP,
                b,
                e,
                scope_key=_fake_id("scope_bridge"),
                scope_status=SCOPE_VALID,
            ),
    
            _edge(_fake_id("ac_not"), TIER_1, STATE_NOT, a, c),
        ]
    
        policy = ClusterBuildPolicy(allow_tier3_transitivity=False)
    
        # Baseline
>       baseline = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=edges,
            policy=policy,
        )

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:119: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
______ test_build_duplicate_clusters_deterministic_under_random_permutations_with_tier3_transitivity_enabled _______

    def test_build_duplicate_clusters_deterministic_under_random_permutations_with_tier3_transitivity_enabled():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
        d = _fake_id("d")
    
        # When Tier3 transitivity is enabled, Tier3 DUP edges union DSU.
        # We include a Tier3 edge that would otherwise produce a POSSIBLE bridge.
        edges = [
            _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
            _edge(_fake_id("cd"), TIER_1, STATE_DUP, c, d),
            _edge(
                _fake_id("bc_t3_ok"),
                TIER_3,
                STATE_DUP,
                b,
                c,
                scope_key=_fake_id("scope_bridge"),
                scope_status=SCOPE_VALID,
            ),
        ]
    
        policy = ClusterBuildPolicy(allow_tier3_transitivity=True)
    
>       baseline = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=edges,
            policy=policy,
        )

src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
__________________ test_integration_clusters_then_correction_plan_deterministic_under_reordering ___________________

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
    
>       clusters_1 = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=[dup_edge],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py:42: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:4444444444444444444444444444444444444444444444444444444444444444', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_________________________________ test_cluster_list_sorted_by_duplicate_cluster_id _________________________________

    def test_cluster_list_sorted_by_duplicate_cluster_id():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a, b, c = _fake_id("a"), _fake_id("b"), _fake_id("c")
    
        edges = [
            _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
            _edge(_fake_id("bc"), TIER_1, STATE_DUP, b, c),
            _edge(_fake_id("ac_not"), TIER_1, STATE_NOT, a, c),
        ]
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=edges,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:63: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_________________________________ test_duplicate_cluster_id_matches_blake3_of_core _________________________________

    def test_duplicate_cluster_id_matches_blake3_of_core():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a, b, c, d = _fake_id("a"), _fake_id("b"), _fake_id("c"), _fake_id("d")
    
        edges = [
            _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
            _edge(_fake_id("cd"), TIER_2, STATE_DUP, c, d),
            _edge(_fake_id("bc_t3_ok"), TIER_3, STATE_DUP, b, c, scope_key=_fake_id("scope"), scope_status=SCOPE_VALID),
        ]
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=edges,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:87: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
______________________________ test_supporting_ids_are_sorted_unique_for_all_clusters ______________________________

    def test_supporting_ids_are_sorted_unique_for_all_clusters():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a, b, c = _fake_id("a"), _fake_id("b"), _fake_id("c")
    
        edges = [
            _edge(_fake_id("ab"), TIER_1, STATE_DUP, a, b),
            _edge(_fake_id("ab_dup"), TIER_1, STATE_DUP, a, b),  # duplicate support scenario
            _edge(_fake_id("bc"), TIER_2, STATE_DUP, b, c),
        ]
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=edges,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:113: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_______________________________ test_fuzzerlite_random_small_graphs_invariants_hold ________________________________

    def test_fuzzerlite_random_small_graphs_invariants_hold():
        """
        Randomized small graphs (bounded) to catch edge-order / set-handling regressions.
        We do NOT assert exact cluster composition, only invariants.
        """
        rng = random.Random(2026)
    
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        files = [_fake_id(f"f{i}") for i in range(6)]
    
        for trial in range(60):
            edges = []
    
            # Randomly generate 8 edges
            for j in range(8):
                a, b = rng.sample(files, 2)
                tier = rng.choice([TIER_1, TIER_2, TIER_3])
                state = rng.choice([STATE_DUP, STATE_NOT])
    
                dup_id = _fake_id(f"t{trial}_e{j}")
    
                if tier == TIER_3:
                    # 1/3 invalid scope
                    if rng.random() < 0.33:
                        scope_key = None
                        scope_status = SCOPE_INV_ID
                    else:
                        scope_key = _fake_id(f"scope_{trial}_{j}")
                        scope_status = SCOPE_VALID
                    edges.append(_edge(dup_id, tier, state, a, b, scope_key=scope_key, scope_status=scope_status))
                else:
                    edges.append(_edge(dup_id, tier, state, a, b))
    
            # Shuffle input to try to provoke ordering issues
            perm = deepcopy(edges)
            rng.shuffle(perm)
    
>           clusters = build_duplicate_clusters(
                policy_snapshot_id=policy_snapshot_id,
                evidence_snapshot_id=evidence_snapshot_id,
                toolchain_manifest_id=toolchain_manifest_id,
                duplicate_objects=perm,
                policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
            )

src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py:166: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb', 'files': {'file_a_i...666666666666666666666666666666666666666666666666666666666'}, 'state': 'NOT_DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
___________________ test_build_duplicate_clusters_skips_edges_missing_file_ids_without_crashing ____________________

    def test_build_duplicate_clusters_skips_edges_missing_file_ids_without_crashing():
        """
        duplicate_cluster.build_duplicate_clusters is intentionally defensive and
        ignores edges that don't contain valid file ids.
        """
        dup_objs = [
            {"files": {"file_a_id": None, "file_b_id": _fake_id("b")}, "state": STATE_DUP, "tier": TIER_1},
            {"files": {"file_a_id": _fake_id("a")}, "state": STATE_DUP, "tier": TIER_1},
            {"files": {"file_b_id": _fake_id("b")}, "state": STATE_DUP, "tier": TIER_1},
        ]
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=_fake_id("p"),
            evidence_snapshot_id=_fake_id("e"),
            toolchain_manifest_id=_fake_id("t"),
            duplicate_objects=dup_objs,
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py:140: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'files': {'file_a_id': None, 'file_b_id': 'blake3:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_______________________________ test_tier3_invalid_scope_emits_unknown_pair_cluster ________________________________

    def test_tier3_invalid_scope_emits_unknown_pair_cluster():
        a = _fake_id("a")
        b = _fake_id("b")
    
        e3 = {
            "duplicate_object_id": _fake_id("d"),
            "tier": TIER_3,
            "state": STATE_DUP,
            "files": {"file_a_id": a, "file_b_id": b},
            "identity_scope": {
                "identity_scope_key": None,
                "identity_scope_status": SCOPE_INV_ID,
            },
        }
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=_fake_id("policy"),
            evidence_snapshot_id=_fake_id("evidence"),
            toolchain_manifest_id=_fake_id("toolchain"),
            duplicate_objects=[e3],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:43: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:4444444444444444444444444444444444444444444444444444444444444444', 'files': {'file_a_i...'identity_scope_key': None, 'identity_scope_status': 'SCOPE_INVALID_IDENTITY_NOT_RESOLVED'}, 'state': 'DUPLICATE', ...}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_______________________ test_contradiction_not_duplicate_edge_inside_cluster_forces_unknown ________________________

    def test_contradiction_not_duplicate_edge_inside_cluster_forces_unknown():
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
    
        e_ab = {
            "duplicate_object_id": _fake_id("1"),
            "tier": TIER_1,
            "state": STATE_DUP,
            "files": {"file_a_id": a, "file_b_id": b},
        }
        e_bc = {
            "duplicate_object_id": _fake_id("2"),
            "tier": TIER_1,
            "state": STATE_DUP,
            "files": {"file_a_id": b, "file_b_id": c},
        }
        e_ac_not = {
            "duplicate_object_id": _fake_id("3"),
            "tier": TIER_1,
            "state": STATE_NOT,
            "files": {"file_a_id": a, "file_b_id": c},
        }
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=_fake_id("policy"),
            evidence_snapshot_id=_fake_id("evidence"),
            toolchain_manifest_id=_fake_id("toolchain"),
            duplicate_objects=[e_ab, e_bc, e_ac_not],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py:83: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:1111111111111111111111111111111111111111111111111111111111111111', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
_______________ test_tier3_augmentation_inside_confirmed_cluster_changes_basis_to_mixed_and_rehashes _______________

    def test_tier3_augmentation_inside_confirmed_cluster_changes_basis_to_mixed_and_rehashes():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
    
        e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
        e_bc = _edge(_fake_id("bc"), TIER_1, b, c)
    
        e_ac_t3 = _edge(
            _fake_id("ac_t3"),
            TIER_3,
            a,
            c,
            scope_key=_fake_id("scope_aug"),
            scope_status=SCOPE_VALID,
        )
    
>       clusters_base = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=[e_ab, e_bc],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py:61: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
____________________ test_tier3_bridge_emits_possible_cluster_with_scope_key_and_support_union _____________________

    def test_tier3_bridge_emits_possible_cluster_with_scope_key_and_support_union():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
        d = _fake_id("d")
    
        e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
        e_cd = _edge(_fake_id("cd"), TIER_1, c, d)
    
        bridge_scope_key = _fake_id("scope_bridge_1999")
        e_bc_t3 = _edge(
            _fake_id("bc_t3"),
            TIER_3,
            b,
            c,
            scope_key=bridge_scope_key,
            scope_status=SCOPE_VALID,
        )
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=[e_ab, e_cd, e_bc_t3],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=False),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py:115: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
____________________ test_tier3_transitivity_policy_unions_components_instead_of_bridge_cluster ____________________

    def test_tier3_transitivity_policy_unions_components_instead_of_bridge_cluster():
        policy_snapshot_id = _fake_id("policy")
        evidence_snapshot_id = _fake_id("evidence")
        toolchain_manifest_id = _fake_id("toolchain")
    
        a = _fake_id("a")
        b = _fake_id("b")
        c = _fake_id("c")
        d = _fake_id("d")
    
        e_ab = _edge(_fake_id("ab"), TIER_1, a, b)
        e_cd = _edge(_fake_id("cd"), TIER_1, c, d)
    
        e_bc_t3 = _edge(
            _fake_id("bc_t3"),
            TIER_3,
            b,
            c,
            scope_key=_fake_id("scope_bridge_1999"),
            scope_status=SCOPE_VALID,
        )
    
>       clusters = build_duplicate_clusters(
            policy_snapshot_id=policy_snapshot_id,
            evidence_snapshot_id=evidence_snapshot_id,
            toolchain_manifest_id=toolchain_manifest_id,
            duplicate_objects=[e_ab, e_cd, e_bc_t3],
            policy=ClusterBuildPolicy(allow_tier3_transitivity=True),
        )

src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py:163: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py:128: in build_duplicate_clusters
    validate_artifact(obj)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

obj = {'duplicate_object_id': 'blake3:3333333333333333333333333333333333333333333333333333333333333333', 'files': {'file_a_i...2222222222222222222222222222222222222222222222222222222222222'}, 'state': 'DUPLICATE', 'tier': 'TIER_1_BYTE_IDENTICAL'}

    def validate_artifact(obj: Dict[str, Any]) -> None:
        """
        Strict schema enforcement:
        - unknown schema_version => hard-fail
        - jsonschema validation errors => hard-fail
        """
        if "schema_version" not in obj:
>           raise SchemaValidationError("Missing required field: schema_version")
E           aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version

src/aletheia_forensis/dupe_mislabel/validate.py:55: SchemaValidationError
________________________________ test_run_quality_snapshot_calls_build_and_persist _________________________________

tmp_path = PosixPath('/tmp/pytest-of-deck/pytest-0/test_run_quality_snapshot_call0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7f70634097b0>

    def test_run_quality_snapshot_calls_build_and_persist(tmp_path: Path, monkeypatch):
        root = tmp_path / "evidence_store"
    
        calls = {"build": [], "persist": []}
    
        def fake_build_quality_object(*, policy_snapshot, evidence_object):
            calls["build"].append((policy_snapshot, evidence_object))
            # Return a stub object with an ID-like attribute expected by persistence
            return types.SimpleNamespace(quality_object_id=f"blake3:{evidence_object}", to_canonical_json=lambda: "{}")
    
        def fake_persist_quality_object(*, root_evidence_dir, quality_object):
            calls["persist"].append((root_evidence_dir, quality_object.quality_object_id))
            p = root_evidence_dir / "objects" / "blake3" / f"{quality_object.quality_object_id}.json"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("{}", encoding="utf-8")
            return p
    
        monkeypatch.setattr(
            "aletheia_forensis.quality.build.build_quality_object",
            fake_build_quality_object,
            raising=True,
        )
        monkeypatch.setattr(
            "aletheia_forensis.quality.persist.persist_quality_object",
            fake_persist_quality_object,
            raising=True,
        )
    
        policy = object()
        evidence = ["a" * 64, "b" * 64]
    
>       out = run_quality_snapshot(
            root_evidence_dir=root,
            policy_snapshot=policy,
            evidence_objects=evidence,
        )

src/aletheia_forensis/tests/test_quality_snapshot_runner.py:40: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

    def run_quality_snapshot(
        *,
        root_evidence_dir: Path,
        policy_snapshot: Any,
        evidence_objects: Iterable[Any],
    ) -> List[Path]:
        """
        Snapshot-level Quality runner (non-authoritative orchestration).
    
        Inputs:
          - policy_snapshot: authoritative policy object
          - evidence_objects: authoritative EvidenceObjects iterable
    
        Behavior:
          - builds a QualityObject per EvidenceObject (using existing build function)
          - persists each QualityObject using write-once idempotent persistence
          - returns the list of artifact paths
    
        This runner makes NO decisions beyond calling locked subsystem logic.
        """
        from aletheia_forensis.quality.build import build_quality_object  # type: ignore
        from aletheia_forensis.quality.persist import persist_quality_object  # type: ignore
        from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION  # type: ignore
    
        # Policy snapshot id is authoritative and should exist on the policy artifact.
        policy_snapshot_id = None
        if isinstance(policy_snapshot, dict):
            psid = policy_snapshot.get("policy_snapshot_id")
            if isinstance(psid, str) and psid:
                policy_snapshot_id = psid
        if policy_snapshot_id is None:
>           raise ValueError("policy_snapshot missing/invalid 'policy_snapshot_id'")
E           ValueError: policy_snapshot missing/invalid 'policy_snapshot_id'

src/aletheia_forensis/runners/quality_snapshot.py:47: ValueError
============================================= short test summary info ==============================================
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py::test_build_duplicate_clusters_deterministic_under_random_permutations - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_determinism_shuffle.py::test_build_duplicate_clusters_deterministic_under_random_permutations_with_tier3_transitivity_enabled - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py::test_integration_clusters_then_correction_plan_deterministic_under_reordering - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py::test_cluster_list_sorted_by_duplicate_cluster_id - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py::test_duplicate_cluster_id_matches_blake3_of_core - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py::test_supporting_ids_are_sorted_unique_for_all_clusters - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_invariants_fuzzerlite.py::test_fuzzerlite_random_small_graphs_invariants_hold - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py::test_build_duplicate_clusters_skips_edges_missing_file_ids_without_crashing - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py::test_tier3_invalid_scope_emits_unknown_pair_cluster - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_requirements_stop_states.py::test_contradiction_not_duplicate_edge_inside_cluster_forces_unknown - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py::test_tier3_augmentation_inside_confirmed_cluster_changes_basis_to_mixed_and_rehashes - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py::test_tier3_bridge_emits_possible_cluster_with_scope_key_and_support_union - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_dupe_mislabel_tier3_hardening.py::test_tier3_transitivity_policy_unions_components_instead_of_bridge_cluster - aletheia_forensis.dupe_mislabel.validate.SchemaValidationError: Missing required field: schema_version
FAILED src/aletheia_forensis/tests/test_quality_snapshot_runner.py::test_run_quality_snapshot_calls_build_and_persist - ValueError: policy_snapshot missing/invalid 'policy_snapshot_id'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `15f81d8e-6854-440c-a4dc-ad5851e8aa00`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m pytest -q
............................................................................................................ [ 88%]
..............                                                                                               [100%]
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4d86d3b3-5637-45c0-b614-23f960124a1b`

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

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
evidence_objects: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 32, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 87, in run_quality_snapshot
    qo = build_quality_object(**kwargs)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 29, in build_quality_object
    pq_res = derive_pq(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
        prior_pq=prior_pq,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/pq.py", line 125, in derive_pq
    visual = extract_visual_signals(evidence_object)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/signals.py", line 37, in extract_visual_signals
    video = evidence_object.primary_video_stream
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'dict' object has no attribute 'primary_video_stream'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `7f87e3c1-f2b9-46b0-8b72-5c8df9204eff`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List
from types import SimpleNamespace

from aletheia_forensis.runners.quality_snapshot import run_quality_snapshot

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

POLICY_PATH = REPO / "config/policies/snapshots/blake3/blake3_9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1.json"
EVIDENCE_OBJECT_IDS = [
    "blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811",
    "blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9",
    "blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a",
]

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

def load_json_by_id(root: Path, artifact_id: str) -> Dict[str, Any]:
    matches = list(root.rglob(f"{artifact_id}.json"))
    if not matches:
        raise SystemExit(f"ERROR: could not find JSON for {artifact_id} under {root}")
    matches.sort(key=lambda p: (len(str(p)), str(p)))
    return json.loads(matches[0].read_text(encoding="utf-8"))

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_obj = json.loads(POLICY_PATH.read_text(encoding="utf-8"))

# Load dicts, then wrap to attribute objects expected by quality code.
evidence_dicts: List[Dict[str, Any]] = [load_json_by_id(EVIDENCE_STORE, oid) for oid in EVIDENCE_OBJECT_IDS]
evidence_objects = [dict_to_ns(d) for d in evidence_dicts]

out_paths = run_quality_snapshot(
    root_evidence_dir=EVIDENCE_STORE,
    policy_snapshot=policy_obj,
    evidence_objects=evidence_objects,
)

print("POLICY_SNAPSHOT_PATH:", str(POLICY_PATH))
print("QUALITY_SNAPSHOT_OUTPUTS:")
for p in out_paths:
    print(" -", str(p))
PY
Traceback (most recent call last):
  File "<stdin>", line 43, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py", line 57, in run_quality_snapshot
    raise ValueError("quality.build.build_quality_object requires dict evidence_object with ids")
ValueError: quality.build.build_quality_object requires dict evidence_object with ids
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `32e02cf2-f0aa-45e9-93d0-0298378ce29c`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,140p' src/aletheia_forensis/runners/quality_snapshot.py
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Iterable, List
import inspect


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
        # Always pass the stable minimal args first.
        kwargs: Dict[str, Any] = {
            "policy_snapshot": policy_snapshot,
            "evidence_object": ev,
        }

        # If the builder expects the new explicit fields, we must be able to derive them
        # from authoritative dict artifacts.
        needs_new = any(
            k in params
            for k in ("evidence_object_id", "evidence_snapshot_id", "policy_snapshot_id", "determinism_envelope")
        )

        if needs_new:
            if not isinstance(policy_snapshot, dict):
                raise ValueError("quality.build.build_quality_object requires dict policy_snapshot with policy_snapshot_id")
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

            # Only provide kwargs that the builder actually accepts.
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
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `1c6a9415-de38-4437-a075-9c1514b6bd40`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List

from aletheia_forensis.quality.build import build_quality_object
from aletheia_forensis.quality.persist import persist_quality_object
from aletheia_forensis.quality.schema import QUALITY_SCHEMA_VERSION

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

def dict_to_ns(x: Any) -> Any:
    if isinstance(x, dict):
        return SimpleNamespace(**{k: dict_to_ns(v) for k, v in x.items()})
    if isinstance(x, list):
        return [dict_to_ns(v) for v in x]
    return x

if not POLICY_PATH.exists():
    raise SystemExit(f"ERROR: missing policy snapshot file: {POLICY_PATH}")

policy_snapshot = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
policy_snapshot_id = policy_snapshot.get("policy_snapshot_id")
if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id:
    raise SystemExit("ERROR: policy snapshot missing/invalid policy_snapshot_id")

out_paths: List[Path] = []

for oid in EVIDENCE_OBJECT_IDS:
    ev_dict = load_json_by_id(EVIDENCE_STORE, oid)

    evidence_object_id = ev_dict.get("evidence_object_id")
    evidence_snapshot_id = ev_dict.get("evidence_snapshot_id")
    if not isinstance(evidence_object_id, str) or not evidence_object_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_object_id")
    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id:
        raise SystemExit(f"ERROR: {oid}: missing/invalid evidence_snapshot_id")

    # Attribute view for PQ/EC signal extraction.
    ev_obj = dict_to_ns(ev_dict)

    determinism_envelope: Dict[str, Any] = {
        "file_hash": ev_dict.get("file_hash"),
PY  print(" -", str(p))ATHS:") str(POLICY_PATH))=EVIDENCE_STORE, quality_object=qo)
Traceback (most recent call last):
  File "<stdin>", line 70, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/build.py", line 29, in build_quality_object
    pq_res = derive_pq(
        evidence_object=evidence_object,
        policy_snapshot=policy_snapshot,
        prior_pq=prior_pq,
    )
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/pq.py", line 125, in derive_pq
    visual = extract_visual_signals(evidence_object)
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/quality/signals.py", line 37, in extract_visual_signals
    video = evidence_object.primary_video_stream
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'types.SimpleNamespace' object has no attribute 'primary_video_stream'
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `56d16758-e472-411e-9b46-914d81721778`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

REPO = Path(".").resolve()
EVIDENCE_STORE = (REPO / "evidence_store").resolve()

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

def summarize(obj: Dict[str, Any]) -> Dict[str, Any]:
    # Pull likely stream-related fields without assuming names.
    keys = sorted(obj.keys())

    def pick(k: str) -> Any:
        v = obj.get(k)
        if isinstance(v, (str, int, float, type(None), bool)):
            return v
        if isinstance(v, list):
            return {"type": "list", "len": len(v), "first_keys": sorted(v[0].keys()) if v and isinstance(v[0], dict) else None}
        if isinstance(v, dict):
            return {"type": "dict", "keys": sorted(v.keys())}
        return {"type": type(v).__name__}

    interesting = [k for k in keys if any(s in k.lower() for s in ("stream", "video", "audio", "probe", "ffprobe", "tracks", "media", "container", "duration", "runtime"))]

    out = {
        "schema_version": obj.get("schema_version"),
        "evidence_object_id": obj.get("evidence_object_id"),
        "evidence_snapshot_id": obj.get("evidence_snapshot_id"),
        "file_hash": obj.get("file_hash"),
        "top_level_keys": keys,
        "interesting_keys": interesting,
        "interesting_summaries": {k: pick(k) for k in interesting},
        "has_primary_video_stream": ("primary_video_stream" in obj),
        "has_primary_audio_stream": ("primary_audio_stream" in obj),
    }
    return out

for oid in EVIDENCE_OBJECT_IDS:
    obj = load_json_by_id(EVIDENCE_STORE, oid)
    print("\n=== EVIDENCE_OBJECT ===", oid)
    s = summarize(obj)
    for k in ("schema_version","evidence_object_id","evidence_snapshot_id","file_hash","has_primary_video_stream","has_primary_audio_stream"):
        print(f"{k}: {s[k]}")
    print("interesting_keys:", s["interesting_keys"])
PY      print(" -", k, "=>", v)summaries"].items(): new structure is

=== EVIDENCE_OBJECT === blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811
schema_version: 1.0
evidence_object_id: blake3:2e55402acbbf994d9984a5f40289e9899a1e8fc14bbd539d29178d96961b5811
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
file_hash: blake3:6c2cb421dd80ea54c83e8a5a493f51ff06cb006e196cf243598711489506c34f
has_primary_video_stream: False
has_primary_audio_stream: False
interesting_keys: []
interesting_summaries:

=== EVIDENCE_OBJECT === blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
schema_version: 1.0
evidence_object_id: blake3:585dfe2b2bb52b4051110bfd0c4a8eca3e441016a1dee85bab4081e034a758c9
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
file_hash: blake3:0e93f49dfb7e26782375298744b11fc3f1c5b2d87341d90b590866de87981c59
has_primary_video_stream: False
has_primary_audio_stream: False
interesting_keys: []
interesting_summaries:

=== EVIDENCE_OBJECT === blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a
schema_version: 1.0
evidence_object_id: blake3:3f32b5ce0e107fce6658f7d2a9917966e964be448710544752488f545ced0a5a
evidence_snapshot_id: blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954
file_hash: blake3:7edd53f70f1b5a2126496a02669cfc6df3f1822df47b8ee94bfbf13360a240f8
has_primary_video_stream: False
has_primary_audio_stream: False
interesting_keys: []
interesting_summaries:
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `0e3b732d-674a-49d4-a5f6-e3cda80a5d4f`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
sed -n '1,220p' src/aletheia_forensis/quality/signals.py && \
echo "-----" && \
sed -n '1,240p' src/aletheia_forensis/quality/pq.py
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
-----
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
(deck@steamdeck aletheia-forensis)$ 
