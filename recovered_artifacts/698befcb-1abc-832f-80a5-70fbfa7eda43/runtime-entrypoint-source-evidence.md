# Runtime CLI absence and historical actual source

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9k. AI Operator _ Library Doctor_698befcb-1abc-832f-80a5-70fbfa7eda43.raw.json` (blob `26889e38ec76564cc2e0e2a13cac34046911aca0`); Markdown blob `47fc6516c1b69c8e13ffe17b3f767a31477f16e6`. Historical evidence only, not new authorization or runtime certification.

## Source user message `df053030-64aa-4a84-840d-05007a2cee5d`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1"
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `e52b30e3-b7a3-4b35-8180-175e814bfdf8`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -lt logs/sessions | head -n 10 && \
echo "---- newest correction plans ----" && ls -lt evidence_store/plans/correction_plans/blake3 | head -n 10 && \
echo "---- newest correction dry runs ----" && ls -lt evidence_store/reports/correction_dry_run/blake3 | head -n 10 && \
echo "---- newest safety bundles ----" && ls -lt evidence_store/reports/safety_bundle/blake3 | head -n 10
total 4
-rw-r--r-- 1 deck deck 476 Feb 10 16:28 quality_persist_optionB_2026-02-10T16:28:37-07:00.log
---- newest correction plans ----
total 12
-rw-r--r-- 1 deck deck 1526 Feb 10 18:06 blake3_ab753515e62b8292c24f4874ea10ecad908ff37795266471815ab006ca8a0d7f.json
-rw------- 1 deck deck 1296 Feb 10 17:26 blake3_c7b4b97ddd659f1d0ae43ec7ec2f38dcdf6dffb921c42d821ef00ed8955655e5.json
-rw------- 1 deck deck 1296 Feb 10 17:17 blake3_5582c4a8f020d5473474bbb7c0064c16f440589667f1ec5729d828b7e9d41c80.json
---- newest correction dry runs ----
total 8
-rw-r--r-- 1 deck deck 1253 Feb 10 19:46 blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.json
-rw-r--r-- 1 deck deck 1253 Feb 10 17:53 blake3_e9e1eb8e96b6089b1f924a121bfc6d6f2e1013b01273f4a7e8c0248e1d63e271.json
---- newest safety bundles ----
total 12
-rw-r--r-- 1 deck deck 1258 Feb 10 19:49 blake3_66e3bea3c7864e4448c0a3691cf9e5bc33b9eef288eaec8444498991c0f39b94.dry_run.json
-rw-r--r-- 1 deck deck 1059 Feb 10 19:49 blake3_d0a3ba60a8dc59d14cacf661f35a50d05fe66380aac906298334561648c6f434.approval_request.json
-rw-r--r-- 1 deck deck  576 Feb 10 19:49 blake3_a68c5ee92e17b7dfae8f688163183c4aacdb59b7d351b2670c57221df6c1f1cc.safety_plan.json
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `d4f422af-bb70-4173-a75f-54f1fbcd1b33`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ts="$(date -u +%Y%m%dT%H%M%SZ)" && \
set -x && \
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library \
  --media-root "/run/media/deck/20 TB/diagnosis_test" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --toolchain-manifest-id "toolchain_dev_diagnosis_test_v1" \
  > "logs/sessions/run_library_${ts}.out.log" \
  2> "logs/sessions/run_library_${ts}.err.log" ; \
echo "EXIT=$?" && \
echo "STDERR_LOG=logs/sessions/run_library_${ts}.err.log" && \
echo "STDOUT_LOG=logs/sessions/run_library_${ts}.out.log" && \
ls -lh "logs/sessions/run_library_${ts}.out.log" "logs/sessions/run_library_${ts}.err.log"
+ PYTHONUNBUFFERED=1
+ PYTHONPATH=src
+ ./.venv/bin/python -m aletheia_forensis.run_library --media-root '/run/media/deck/20 TB/diagnosis_test' --policy-snapshot-id blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1 --toolchain-manifest-id toolchain_dev_diagnosis_test_v1
+ echo EXIT=0
EXIT=0
+ echo STDERR_LOG=logs/sessions/run_library_20260211T031107Z.err.log
STDERR_LOG=logs/sessions/run_library_20260211T031107Z.err.log
+ echo STDOUT_LOG=logs/sessions/run_library_20260211T031107Z.out.log
STDOUT_LOG=logs/sessions/run_library_20260211T031107Z.out.log
+ ls --color=auto -lh logs/sessions/run_library_20260211T031107Z.out.log logs/sessions/run_library_20260211T031107Z.err.log
-rw-r--r-- 1 deck deck 0 Feb 10 20:11 logs/sessions/run_library_20260211T031107Z.err.log
-rw-r--r-- 1 deck deck 0 Feb 10 20:11 logs/sessions/run_library_20260211T031107Z.out.log
++ __steamos_prompt_command '(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local rc=0
++ local 'ps1=(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local partset
++ ischroot
+++ diff -q /proc/1/mountinfo /proc/self/mountinfo
++ test -n ''
++ [[ 0 -ne 0 ]]
++ PS1='(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ return 0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `a802dbc0-75a5-41e6-b889-4c6c50c3ec90`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '1,240p' src/aletheia_forensis/run_library.py
+ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
+ sed -n 1,240p src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
++ __steamos_prompt_command '(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local rc=0
++ local 'ps1=(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local partset
++ ischroot
+++ diff -q /proc/1/mountinfo /proc/self/mountinfo
++ test -n ''
++ [[ 0 -ne 0 ]]
++ PS1='(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ return 0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `02bac2bd-93cc-4014-92c5-85fea8474895`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && tail -n 80 src/aletheia_forensis/run_library.py
+ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
+ tail -n 80 src/aletheia_forensis/run_library.py
"""
Aletheia Forensis — Authoritative Runtime Entry Point

This module is the ONLY supported execution entry point for the system.

Rules enforced:
- No runner may return results directly
- All execution paths MUST terminate through Subsystem 6
- Exactly one TerminalOutput is always produced
- Bypass attempts HARD FAIL
"""

from typing import Iterable, Sequence

from aletheia_forensis.termination.orchestrator import (
    orchestrate_termination,
    TerminationResult,
    TerminationOrchestrationError,
)
from aletheia_forensis.termination.claims import Claim


class RuntimeExecutionError(RuntimeError):
    """
    Raised when runtime execution violates termination governance.
    """
    pass


def run_library(
    *,
    evaluated_claims: Sequence[Claim],
    all_claim_ids: Iterable[str],
) -> TerminationResult:
    """
    Execute the Aletheia Forensis runtime and FORCE termination.

    This function is intentionally narrow:
    - It accepts evaluated claims only
    - It always returns a TerminationResult
    - It is not permitted to return intermediate data

    Any attempt to bypass termination is illegal.
    """

    # Defensive: claims must already be evaluated
    for claim in evaluated_claims:
        if not isinstance(claim, Claim):
            raise RuntimeExecutionError(
                "run_library received non-Claim object"
            )

    try:
        return orchestrate_termination(
            evaluated_claims=evaluated_claims,
            all_claim_ids=all_claim_ids,
        )
    except TerminationOrchestrationError as e:
        raise RuntimeExecutionError(
            f"Termination orchestration failed: {e}"
        ) from e
++ __steamos_prompt_command '(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local rc=0
++ local 'ps1=(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local partset
++ ischroot
+++ diff -q /proc/1/mountinfo /proc/self/mountinfo
++ test -n ''
++ [[ 0 -ne 0 ]]
++ PS1='(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ return 0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `200eb0c2-9643-44c0-a2d7-cc9143afd81e`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs --fixed-strings "--media-root" src/aletheia_forensis
+ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
+ rg -n --hidden --no-ignore-vcs --fixed-strings --media-root src/aletheia_forensis
rg: unrecognized flag --media-root
++ __steamos_prompt_command '(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local rc=2
++ local 'ps1=(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ local partset
++ ischroot
+++ diff -q /proc/1/mountinfo /proc/self/mountinfo
++ test -n ''
++ [[ 2 -ne 0 ]]
++ ps1='(\[\033[31;1m\]2\[\033[0m\])(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ PS1='(\[\033[31;1m\]2\[\033[0m\])(\[\033[1;32m\]\u@\h\[\033[1;34m\] \W\[\033[0m\])\$ '
++ return 2
(2)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `4cd528cf-ce81-4575-ae9e-d304501caf74`

(1)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs --fixed-strings -- "--media-root" src/aletheia_forensis
(1)(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `b7ff6a94-07ef-4d3e-b1f5-5359b6238d4c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && rg -n --hidden --no-ignore-vcs "argparse.ArgumentParser" src/aletheia_forensis
src/aletheia_forensis/advisory/cli.py
253:def build_arg_parser() -> argparse.ArgumentParser:
254:    p = argparse.ArgumentParser(
261:    common = argparse.ArgumentParser(add_help=False)

src/aletheia_forensis/dev_diagnosis_test.py
510:    parser = argparse.ArgumentParser(

src/aletheia_forensis/runners/correction_dry_run.py
57:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.correction_dry_run")

src/aletheia_forensis/runners/quality_snapshot.py
135:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.quality_snapshot")

src/aletheia_forensis/runners/dupe_mislabel_snapshot.py
70:    ap = argparse.ArgumentParser(prog="python -m aletheia_forensis.runners.dupe_mislabel_snapshot")

src/aletheia_forensis/dev_file_location_index.py
140:    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `bc53ade8-2e94-4210-a56e-6da9bde1fa0a`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && sed -n '480,620p' src/aletheia_forensis/dev_diagnosis_test.py
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": "No diagnostic issues detected from authoritative-derived inputs for this scope.",
                }
            )

        report = {
            "schema_id": _DOCTOR_REPORT_SCHEMA_ID,
            "schema_version": "1.0",
            "doctor_report_id": "dr_placeholder",
            "evidence_snapshot_id": evidence_snapshot_id,
            "policy_snapshot_id": policy_snapshot_id,
            "toolchain_manifest_id": toolchain_manifest_id,
            "operator_scope": dict(operator_scope),
            "inputs": list(inputs),
            "findings": findings,
            "determinism": {
                "input_artifact_ids": sorted(input_artifact_ids),
                "model_hash": None,
                "advisory_retrieval_set_id": None,
            },
        }

        built = build_doctor_report(report)
        validate_doctor_report_dict(built)
        return built

    return doctor


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="dev_diagnosis_test",
        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects and run operator diagnostics.",
    )
    parser.add_argument(
        "media_root",
        type=str,
        help="Path to a small test folder containing movies, TV episodes, or mixed content.",
    )
    args = parser.parse_args(argv)

    media_root = Path(args.media_root).expanduser().resolve()
    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root must be an existing directory: {media_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # 1) PolicySnapshot (idempotent)
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj={
            "policy_snapshot_version": "1.0",
            "expected_probes": [],
            "notes": f"dev_diagnosis_test: {media_root}",
        },
    )

    # 2) Extractor provenance (local filesystem scanner)
    extractor_config_bytes = b"dev_diagnosis_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_diagnosis_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    # 3) Enumerate files and compute hashes
    files: List[Tuple[str, int]] = []
    paths: List[Path] = []
    by_hash: Dict[str, List[str]] = {}

    for p in _iter_media_files(media_root):
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))

    if not files:
        raise SystemExit(f"No video files found under: {media_root}")

    # 4) EvidenceSnapshot
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects
    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}
    evidence_object_id_to_file_hash: Dict[str, str] = {}

    duration_bucket_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_bucket_to_paths: Dict[int, List[str]] = {}

    ffprobe_available = shutil.which("ffprobe") is not None
    ffprobe_durations: List[Tuple[str, float, int]] = []

    # For episodic detection derived from ffprobe:
    duration_by_oid: Dict[str, float] = {}
    per_oid_weak_duration_window: Dict[str, str] = {}
    per_oid_tags_reason: Dict[str, str] = {}
    per_oid_chapters_reason: Dict[str, str] = {}

    episodic_candidate_oids: List[str] = []
    episodic_candidate_reasons: Dict[str, str] = {}
    episodic_candidate_paths: Dict[str, str] = {}

    for (file_hash, size), p in zip(files, paths):
        ev = EvidenceObject.build(
            evidence_snapshot_id=snap["evidence_snapshot_id"],
            policy_snapshot_id=policy_rec.policy_snapshot_id,
            file_hash=file_hash,
            extractor_binary_hash=extractor["extractor_binary_hash"],
            extractor_config_hash=extractor["extractor_config_hash"],
            file_size=size,
        )

        persist_evidence_object_immutable(
            evidence_store_root=root_evidence_dir,
            obj=ev,
        )

        evidence_object_ids.append(ev.evidence_object_id)
        file_hash_to_evidence_object_ids.setdefault(file_hash, []).append(ev.evidence_object_id)
        evidence_object_id_to_file_hash[ev.evidence_object_id] = file_hash

        if ffprobe_available:
            probe = _ffprobe_probe(p)

            raw = probe.get("duration_raw")
            sec_round = probe.get("duration_rounded_seconds")
            if isinstance(raw, float) and isinstance(sec_round, int):
                ffprobe_durations.append((str(p), raw, sec_round))
                duration_by_oid[ev.evidence_object_id] = raw
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ab72e4da-6593-4770-82ed-56f532c5f48c`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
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

## Source user message `1f88217f-063c-4d20-97aa-78dfcff42ab6`

(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.runners.dupe_mislabel_snapshot \
  --repo-root "/home/deck/ai-computer-diagnostician/aletheia-forensis" \
  --policy-snapshot-id "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1" \
  --evidence-snapshot-id "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954" \
  --toolchain-manifest-id "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe" \
| tee "/tmp/dupe_mislabel_plan.json" >/dev/null && \
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from pathlib import Path
import json

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")
out = json.loads(Path("/tmp/dupe_mislabel_plan.json").read_text(encoding="utf-8"))
pid = out["plan_id"]
dst = repo / "evidence_store/plans/correction_plans/blake3" / ("blake3_" + pid.split(":",1)[1] + ".json")
dst.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
print("WROTE_PLAN:", str(dst))
PY && \
ls -lt evidence_store/plans/correction_plans/blake3 | head -n 5
> 

---

## Source user message `13d11c12-365c-4941-a622-b45eaaf46e4c`

(130)(deck@steamdeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis && PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

import io
import json
from contextlib import redirect_stdout
from pathlib import Path

from aletheia_forensis.runners import dupe_mislabel_snapshot

repo = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis")

argv = [
    "--repo-root", str(repo),
    "--policy-snapshot-id", "blake3:9c8a95705f236e7d12128d184db454537fd11f1694c0ddc0d1d671b54ee282e1",
    "--evidence-snapshot-id", "blake3:3d4f71526b47e78576376c54d2b0078a03fbcc0ba07cd246d24d02229060c954",
    "--toolchain-manifest-id", "blake3:92d7377d6ca756fc1f4c846bb459b1d9398f53e206288d45288eee0a0ce70bbe",
]

buf = io.StringIO()
with redirect_stdout(buf):
    rc = dupe_mislabel_snapshot.main(argv)
out = buf.getvalue().strip()
if rc != 0:
    raise SystemExit(f"runner returned non-zero: {rc}")
if not out:
    raise SystemExit("runner produced no output")
plan = json.loads(out)

pid = plan["plan_id"]
dst = repo / "evidence_store/plans/correction_plans/blake3" / ("blake3_" + pid.split(":",1)[1] + ".json")
dst.write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")

print("RUNNER_RC:", rc)
print("PLAN_ID:", pid)
print("WROTE_PLAN:", dst)
PY
RUNNER_RC: 0
PLAN_ID: blake3:e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6
WROTE_PLAN: /home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/plans/correction_plans/blake3/blake3_e7e4d926d4fa64245d66d85666be1dc06fe35556e4efcbb6297b630f3d2093c6.json
(deck@steamdeck aletheia-forensis)$ 
