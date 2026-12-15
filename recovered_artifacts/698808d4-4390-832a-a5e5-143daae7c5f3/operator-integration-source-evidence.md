# Actual entrypoints, source and import findings

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9g. AI Operator _ Library Doctor_698808d4-4390-832a-a5e5-143daae7c5f3.raw.json` (blob `392c4604e30cdfd743b18ca113692561709eed33`); Markdown blob `e7a0189cccd33c15655db84576e73a3a5721c54b`. Historical evidence only, not new authorization or runtime certification.

## Source user message `a427ad29-014d-4ef6-868d-e43dc591a86f`

(130)(deck@ExosSteamDeck aletheia-forensis)$ PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python: No module named aletheia_forensis.dev_movies_test
/home/deck/ai-computer-diagnostician/aletheia-forensis/.venv/bin/python: No module named aletheia_forensis.dev_movies_test
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `ca4a4065-334a-4974-a7ad-e38d155c850c`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
ls -1 src/aletheia_forensis/dev_*.py
src/aletheia_forensis/dev_diagnosis_test.py
src/aletheia_forensis/dev_file_location_index.py
src/aletheia_forensis/dev_smoke.py
src/aletheia_forensis/dev_smoke_quality.py
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `d7c977fc-c466-42b2-9a94-108b20b9588a`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library "/run/media/deck/20 TB/movies_test"
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `1daa0b0a-3e17-4c81-b39f-477bd8d0e21b`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) capture exit code
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library "/run/media/deck/20 TB/movies_test"
echo "exit_code=$?"

# 2) force usage/help text
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.run_library -h
echo "exit_code=$?"

# 3) show whether the module even has a CLI entrypoint
python - <<'PY'
import inspect
import aletheia_forensis.run_library as rl
print("module:", rl.__file__)
print("has_main:", hasattr(rl, "main"))
if hasattr(rl, "main"):
    print("main_sig:", str(inspect.signature(rl.main)))
PY
exit_code=0
exit_code=0
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'aletheia_forensis'
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `a3b9eb9a-2e2b-4c19-a4d3-845a006afe15`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.run_library as rl
print("module:", rl.__file__)
print("attrs:", [a for a in ("main","run_library","run","cli") if hasattr(rl,a)])
for a in ("main","run_library","run","cli"):
    if hasattr(rl,a):
        fn = getattr(rl,a)
        if callable(fn):
            print(a+"_sig:", inspect.signature(fn))
PY
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
attrs: ['run_library']
run_library_sig: (*, evaluated_claims: Sequence[aletheia_forensis.termination.claims.Claim], all_claim_ids: Iterable[str]) -> aletheia_forensis.termination.orchestrator.TerminationResult
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `e8991c06-68f5-46f3-a723-e462ed167fdb`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.operator.runner -h
echo "exit_code=$?"
exit_code=0
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `b2e0b2a6-b47c-4c98-b571-61a904855464`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.operator.runner as r

print("module:", r.__file__)

# list likely entrypoints (callables only)
cands = []
for name in dir(r):
    if name.startswith("_"):
        continue
    obj = getattr(r, name)
    if callable(obj):
        cands.append(name)

# prioritize names that smell like entrypoints
priority = [n for n in cands if any(k in n.lower() for k in ("main","run","doctor","report","operator","execute","pipeline"))]
rest = [n for n in cands if n not in priority]

print("callables_priority:", priority)
print("callables_other_sample:", rest[:30])

for n in priority[:12]:
    fn = getattr(r, n)
    try:
        print(f"{n}_sig:", inspect.signature(fn))
    except Exception as e:
        print(f"{n}_sig: <unavailable> ({e})")
PY
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/operator/runner.py
callables_priority: ['DoctorFn', 'OperatorRunnerError', 'run_operator']
callables_other_sample: ['Any', 'Callable', 'Dict', 'Mapping', 'Optional']
DoctorFn_sig: (*args, **kwargs)
OperatorRunnerError_sig: <unavailable> (no signature found for builtin type <class 'aletheia_forensis.operator.runner.OperatorRunnerError'>)
run_operator_sig: (*, operator_scope: 'Mapping[str, Any]', doctor: 'DoctorFn', advisory_packet: 'Optional[Mapping[str, Any]]' = None) -> 'Dict[str, Any]'
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `e3f1ee97-ecf0-4fbd-bc08-999fd88f612b`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "def (doctor_|run_doctor|build_doctor|movies_doctor|diagnosis_doctor)|run_operator\(" src/aletheia_forensis
src/aletheia_forensis/dev_diagnosis_test.py
731:    report = run_operator(operator_scope=operator_scope, doctor=doctor)

src/aletheia_forensis/operator/ids.py
13:def build_doctor_report_id(canonical_payload: Dict[str, Any]) -> str:

src/aletheia_forensis/operator/build.py
76:def build_doctor_report(report: Dict[str, Any]) -> Dict[str, Any]:

src/aletheia_forensis/operator/runner.py
20:def run_operator(
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `7037994f-5858-4f92-94a2-f247ace30d6c`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
python - <<'PY'
import json
from pathlib import Path

p = Path("src/aletheia_forensis/operator/schemas/OperatorScopeSchema_1.json")
obj = json.loads(p.read_text(encoding="utf-8"))
print("id:", obj.get("$id"))
print("required:", obj.get("required"))
print("properties:", sorted((obj.get("properties") or {}).keys()))
PY
id: None
required: ['schema_id', 'schema_version', 'identity_scope_ids', 'allowed_issue_types']
properties: ['allowed_issue_types', 'identity_scope_ids', 'schema_id', 'schema_version']
(deck@ExosSteamDeck aletheia-forensis)$ 

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
sed -n '650,780p' src/aletheia_forensis/dev_diagnosis_test.py

    # Final candidate selection (deterministic):
    # strong: tags OR chapters OR cluster(>=3 members)
    # weak:  weak duration window (single-file hint; helps BONES-style rips)
    all_oids_sorted = sorted(evidence_object_ids)
    for oid in all_oids_sorted:
        strong_reason: Optional[str] = None
        if oid in per_oid_tags_reason:
            strong_reason = per_oid_tags_reason[oid]
        elif oid in per_oid_chapters_reason:
            strong_reason = per_oid_chapters_reason[oid]
        elif oid in cluster_members:
            strong_reason = cluster_members[oid]

        if strong_reason is not None:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = strong_reason
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    # Weak-only candidates (only add if not already strong).
    for oid in all_oids_sorted:
        if oid in episodic_candidate_reasons:
            continue
        if oid in per_oid_weak_duration_window:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = per_oid_weak_duration_window[oid]
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    print("DEV_DIAGNOSIS_TEST_OK")
    print("media_root:", str(media_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))

    print("ffprobe_available:", bool(ffprobe_available))
    if ffprobe_available:
        print("ffprobe_durations (path | raw_seconds | rounded_seconds):")
        for path_s, raw_s, sec_s in sorted(ffprobe_durations, key=lambda x: x[0]):
            print(f" - {path_s} | {raw_s} | {sec_s}")

        print("episodic_candidates (evidence_object_id | reason | path):")
        for oid in sorted(set(episodic_candidate_oids)):
            print(
                f" - {oid} | {episodic_candidate_reasons.get(oid, 'unknown_reason')} | {episodic_candidate_paths.get(oid, 'unknown_path')}"
            )

    # 6) Operator doctor report
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_diagnosis_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE"],
    }

    inputs = [
        {"artifact_id": snap["evidence_snapshot_id"], "schema_key": "evidence_snapshot", "authoritative": True},
        {"artifact_id": policy_rec.policy_snapshot_id, "schema_key": "policy_snapshot", "authoritative": True},
    ]
    for oid in sorted(evidence_object_ids):
        inputs.append({"artifact_id": oid, "schema_key": "evidence_object", "authoritative": True})

    doctor = _make_doctor(
        evidence_snapshot_id=snap["evidence_snapshot_id"],
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        toolchain_manifest_id=_TOOLCHAIN_MANIFEST_ID,
        operator_scope=operator_scope,
        input_artifact_ids=[i["artifact_id"] for i in inputs],
        inputs=inputs,
        file_hash_to_evidence_object_ids=file_hash_to_evidence_object_ids,
        file_hash_to_paths=by_hash,
        duration_bucket_to_evidence_object_ids=duration_bucket_to_evidence_object_ids,
        duration_bucket_to_paths=duration_bucket_to_paths,
        evidence_object_id_to_file_hash=evidence_object_id_to_file_hash,
        ffprobe_available=ffprobe_available,
        runtime_bucket_seconds=_RUNTIME_BUCKET_SECONDS,
        episodic_candidate_oids=sorted(set(episodic_candidate_oids)),
        episodic_candidate_reasons=dict(episodic_candidate_reasons),
        episodic_candidate_paths=dict(episodic_candidate_paths),
    )

    report = run_operator(operator_scope=operator_scope, doctor=doctor)
    validate_doctor_report_dict(dict(report))

    report_path = persist_doctor_report(
        evidence_store_root=root_evidence_dir,
        report=report,
    )

    print("doctor_report_id:", report["doctor_report_id"])
    print("doctor_report_path:", str(report_path))
    print("doctor_findings:", len(report["findings"]))

    loaded = json.loads(report_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)

    # Deterministic expected finding codes derived from authoritative-derived facts
    expected: List[str] = []

    has_dupes = any(len(ps) > 1 for ps in by_hash.values())
    if has_dupes:
        expected.append("DUPLICATE_CONTENT")

    has_runtime_candidates = False
    if ffprobe_available:
        for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
            oids = sorted(set(oids_any))
            if len(oids) <= 1:
                continue
            hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
            hashes.discard(None)
            if len(hashes) > 1:
                has_runtime_candidates = True
                break
    if has_runtime_candidates:
        expected.append("POSSIBLE_SAME_RUNTIME")

    if len(set(episodic_candidate_oids)) > 0:
        expected.append("POSSIBLE_EPISODIC_CONTENT")

    if not expected:
        expected.append("NO_ISSUES_DETECTED")

    codes = sorted(f["finding_code"] for f in loaded["findings"])
    assert codes == sorted(expected), (codes, expected)

    print("doctor_findings_verified:", ",".join(codes))


if __name__ == "__main__":
    main()
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `92254d30-945a-4462-94d6-08e0817594bc`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

# 1) find where _make_doctor is defined
rg -n "def _make_doctor" -n src/aletheia_forensis/dev_diagnosis_test.py

# 2) print the full _make_doctor implementation (give enough context)
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/dev_diagnosis_test.py")
lines = p.read_text(encoding="utf-8").splitlines()
# crude: print the first occurrence of "def _make_doctor" and the next ~220 lines
for i, line in enumerate(lines):
    if "def _make_doctor" in line:
        start = max(0, i-5)
        end = min(len(lines), i+220)
        print("\n".join(lines[start:end]))
        break
PY
375:def _make_doctor(
                out.setdefault(oid, reason)

    return out


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],
    duration_bucket_to_evidence_object_ids: Dict[int, List[str]],
    duration_bucket_to_paths: Dict[int, List[str]],
    evidence_object_id_to_file_hash: Dict[str, str],
    ffprobe_available: bool,
    runtime_bucket_seconds: int,
    episodic_candidate_oids: List[str],
    episodic_candidate_reasons: Dict[str, str],
    episodic_candidate_paths: Dict[str, str],
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # Exact duplicates: authoritative by file_hash.
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
        for h in sorted(dup_hashes):
            oids = sorted(set(file_hash_to_evidence_object_ids.get(h, [])))
            path_lines = "\n".join(f" - {p}" for p in sorted(file_hash_to_paths[h]))
            findings.append(
                {
                    "finding_code": "DUPLICATE_CONTENT",
                    "severity": "ACTIONABLE",
                    "stop_state": "BLOCKED_HUMAN",
                    "authoritative_refs": oids,
                    "recommended_action": "REVIEW_DUPLICATES",
                    "explanation": (
                        f"Same file_hash detected at multiple paths.\n"
                        f"file_hash: {h}\n"
                        f"paths:\n{path_lines}"
                    ),
                }
            )

        # Runtime candidates: authoritative-derived (ffprobe).
        if ffprobe_available:
            for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
                oids = sorted(set(oids_any))
                if len(oids) <= 1:
                    continue

                hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
                hashes.discard(None)
                if len(hashes) <= 1:
                    continue

                path_lines = "\n".join(
                    f" - {p}" for p in sorted(duration_bucket_to_paths.get(bucket_sec, []))
                )
                findings.append(
                    {
                        "finding_code": "POSSIBLE_SAME_RUNTIME",
                        "severity": "WARNING",
                        "stop_state": "UNKNOWN_PENDING",
                        "authoritative_refs": oids,
                        "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                        "explanation": (
                            "Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket.\n"
                            f"runtime_bucket_seconds: {bucket_sec} (bucket_size={runtime_bucket_seconds})\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        # Episodic/TV candidate content: authoritative-derived.
        if episodic_candidate_oids:
            lines: List[str] = []
            for oid in sorted(set(episodic_candidate_oids)):
                reason = episodic_candidate_reasons.get(oid, "unknown_reason")
                p = episodic_candidate_paths.get(oid, "unknown_path")
                lines.append(f" - {oid} | {reason} | {p}")

            findings.append(
                {
                    "finding_code": "POSSIBLE_EPISODIC_CONTENT",
                    "severity": "WARNING",
                    "stop_state": "UNKNOWN",
                    "authoritative_refs": sorted(set(episodic_candidate_oids)),
                    "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                    "explanation": (
                        "One or more files appear to be episodic/TV-like based on ffprobe-derived metadata "
                        "(tags/chapters) and/or multi-file duration clustering (>=3 similar files) and/or a weak "
                        "episode-duration window. This is diagnostic only and does not assert identity.\n"
                        "evidence_object_id | reason | path:\n"
                        + "\n".join(lines)
                    ),
                }
            )

        # Baseline finding required by schema: findings must be non-empty.
        if not findings:
            findings.append(
                {
                    "finding_code": "NO_ISSUES_DETECTED",
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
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
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `e450b6c7-b391-4c12-b3ea-3028d01fedc7`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.runners import (
    quality_snapshot,
    operator_reports,
    correction_plan_snapshot,
    correction_dry_run,
    correction_apply,
)

mods = [
    ("runners.quality_snapshot", quality_snapshot),
    ("runners.operator_reports", operator_reports),
    ("runners.correction_plan_snapshot", correction_plan_snapshot),
    ("runners.correction_dry_run", correction_dry_run),
    ("runners.correction_apply", correction_apply),
]

def callables(m):
    out=[]
    for n in dir(m):
        if n.startswith("_"): 
            continue
        o=getattr(m,n)
        if callable(o):
            out.append(n)
    return out

for name, m in mods:
    cs = [n for n in callables(m) if any(k in n.lower() for k in ("run","build","make","snapshot","apply","dry","plan","report"))]
    print("\n==", name, "==")
    print("module:", getattr(m, "__file__", None))
    print("candidates:", cs)
    for n in cs[:12]:
        o=getattr(m,n)
        if callable(o):
            try:
                print(" ", n, ":", inspect.signature(o))
            except Exception as e:
                print(" ", n, ": <no sig>", e)
PY

== runners.quality_snapshot ==
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/quality_snapshot.py
candidates: ['run_quality_snapshot']
  run_quality_snapshot : (*, root_evidence_dir: 'Path', policy_snapshot: 'Any', evidence_objects: 'Iterable[Any]') -> 'List[Path]'

== runners.operator_reports ==
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/operator_reports.py
candidates: ['OperatorReportPersistError', 'persist_doctor_report']
  OperatorReportPersistError : <no sig> no signature found for builtin type <class 'aletheia_forensis.runners.operator_reports.OperatorReportPersistError'>
  persist_doctor_report : (*, evidence_store_root: 'Path', report: 'Mapping[str, Any]') -> 'Path'

== runners.correction_plan_snapshot ==
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_plan_snapshot.py
candidates: ['persist_correction_plan_immutable', 'persist_correction_plan_snapshot']
  persist_correction_plan_immutable : (*, evidence_store_root: 'Path', correction_plan: 'Dict[str, Any]') -> 'Path'
  persist_correction_plan_snapshot : (*, evidence_store_root: 'Path', correction_plan: 'Dict[str, Any]') -> 'Path'

== runners.correction_dry_run ==
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_dry_run.py
candidates: ['build_safety_dry_run_report_from_correction_plan']
  build_safety_dry_run_report_from_correction_plan : (*, correction_plan: 'Mapping[str, Any]', file_location_index: 'Mapping[str, Any]', media_root: 'Path', evidence_snapshot_id: 'str', policy_snapshot_id: 'str', toolchain_manifest_id: 'str') -> 'Dict[str, Any]'

== runners.correction_apply ==
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/runners/correction_apply.py
candidates: ['apply_correction_plan_with_approval']
  apply_correction_plan_with_approval : (*, correction_plan: 'Mapping[str, Any]', dry_run_report: 'Mapping[str, Any]', approval_record: 'Mapping[str, Any]', file_location_index: 'Mapping[str, Any]', media_root: 'Path', evidence_store_root: 'Path') -> 'Dict[str, Any]'
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `c350e49b-e2c8-48bd-b357-9fe7b05825cf`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "file_location_index|build_file_location_index|persist_file_location_index|correction_plan|build_correction_plan|make_correction_plan|CorrectionPlan" src/aletheia_forensis
src/aletheia_forensis/schema/schemas/file_location_index.schema.json
9:    "file_location_index_id",
20:    "file_location_index_id": {

src/aletheia_forensis/runners/correction_dry_run.py
54:def _collect_upstream_object_ids(correction_plan: Mapping[str, Any]) -> List[str]:
56:    for it in correction_plan.get("plan_items", []) or []:
69:        pid = str(correction_plan.get("plan_id") or "")
129:def build_safety_dry_run_report_from_correction_plan(
131:    correction_plan: Mapping[str, Any],
132:    file_location_index: Mapping[str, Any],
139:    Produces a SafetyDryRunReport (schema-valid) describing what the CorrectionPlan would do,
144:    plan_id = str(correction_plan.get("plan_id") or "")
146:        raise ValueError("correction_plan.plan_id missing/invalid")
149:    entries = file_location_index.get("entries")
151:        raise ValueError("file_location_index.entries missing/invalid")
165:    for it in correction_plan.get("plan_items", []) or []:
217:    upstream_object_ids = _collect_upstream_object_ids(correction_plan)
238:        "explanation": "Dry-run report derived from CorrectionPlan + FileLocationIndex. Descriptive paths are snapshot-bound and non-authoritative.",

src/aletheia_forensis/tests/test_correction_apply.py
5:from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
6:from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
7:from aletheia_forensis.runners.correction_apply import apply_correction_plan_with_approval
41:    cp = build_correction_plan(
59:        "file_location_index_id": "blake3:" + "9" * 64,
67:    dry = build_safety_dry_run_report_from_correction_plan(
68:        correction_plan=cp,
69:        file_location_index=fli,
83:    r = apply_correction_plan_with_approval(
84:        correction_plan=cp,
87:        file_location_index=fli,
103:    cp = build_correction_plan(
121:        "file_location_index_id": "blake3:" + "9" * 64,
129:    dry = build_safety_dry_run_report_from_correction_plan(
130:        correction_plan=cp,
131:        file_location_index=fli,
145:    r = apply_correction_plan_with_approval(
146:        correction_plan=cp,
149:        file_location_index=fli,

src/aletheia_forensis/runners/correction_plan_snapshot.py
6:from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
9:def persist_correction_plan_snapshot(
12:    correction_plan: Dict[str, Any],
15:    Runner surface: persist a dupe_mislabel CorrectionPlan into evidence store.
18:      <evidence_store_root>/plans/correction_plans/blake3/<plan_id>.json
20:    return persist_correction_plan_immutable(
22:        correction_plan=correction_plan,

src/aletheia_forensis/schema/validate.py
37:    "file_location_index": ("aletheia_forensis.schema.schemas", "file_location_index.schema.json"),
48:    "file_location_index": {"1.0"},

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_persist.py
5:from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
6:from aletheia_forensis.dupe_mislabel.persist import persist_correction_plan_immutable
9:def test_persist_correction_plan_immutable_idempotent(tmp_path: Path) -> None:
10:    plan = build_correction_plan(
26:    p1 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)
30:    p2 = persist_correction_plan_immutable(evidence_store_root=tmp_path, correction_plan=plan)

src/aletheia_forensis/runners/correction_apply.py
96:def _file_location_map(file_location_index: Mapping[str, Any]) -> Dict[str, List[str]]:
97:    entries = file_location_index.get("entries")
99:        raise ValueError("file_location_index.entries missing/invalid")
154:def apply_correction_plan_with_approval(
156:    correction_plan: Mapping[str, Any],
159:    file_location_index: Mapping[str, Any],
164:    Applies rename/move actions from CorrectionPlan ONLY if safety approval allows it.
169:    - correction_plan.plan_id must be in approval_record.plan_ids
181:    plan_id = str(correction_plan.get("plan_id") or "")
182:    plan_hash = str(correction_plan.get("plan_hash") or "")
184:        raise ValueError("correction_plan missing plan_id/plan_hash")
223:    file_map = _file_location_map(file_location_index)
229:    for it in correction_plan.get("plan_items", []) or []:

src/aletheia_forensis/tests/test_dupe_mislabel_schema_required_fields.py
34:def test_correction_plan_missing_required_fields_hard_fails():
36:        validate_artifact({"schema_version": "CorrectionPlanSchema:1"})

src/aletheia_forensis/tests/test_dev_file_location_index.py
5:from aletheia_forensis.dev_file_location_index import build_file_map

src/aletheia_forensis/tests/test_dupe_mislabel_integration_pipeline.py
7:from aletheia_forensis.dupe_mislabel.correction_plan import (
8:    build_correction_plan,
27:def test_integration_clusters_then_correction_plan_deterministic_under_reordering():
76:    plan_1 = build_correction_plan(
85:    plan_2 = build_correction_plan(

src/aletheia_forensis/tests/test_safety_from_correction_plan.py
3:from aletheia_forensis.dupe_mislabel.correction_plan import PlanItemInput, build_correction_plan
4:from aletheia_forensis.safety.from_correction_plan import build_safety_bundle_from_correction_plan
7:def test_build_safety_bundle_from_correction_plan() -> None:
8:    cp = build_correction_plan(
29:    out = build_safety_bundle_from_correction_plan(
30:        correction_plan=cp,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (
3:    CorrectionPlanError,
4:    build_correction_plan,
16:        build_correction_plan(
25:        raise AssertionError("expected CorrectionPlanError")
26:    except CorrectionPlanError:
30:        build_correction_plan(
39:        raise AssertionError("expected CorrectionPlanError")
40:    except CorrectionPlanError:
46:        build_correction_plan(
58:        raise AssertionError("expected CorrectionPlanError")
59:    except CorrectionPlanError:
83:    a = build_correction_plan(
90:    b = build_correction_plan(

src/aletheia_forensis/tests/test_correction_dry_run.py
5:from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
6:from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
9:def test_dry_run_report_from_correction_plan_smoke(tmp_path: Path) -> None:
10:    cp = build_correction_plan(
29:        "file_location_index_id": "blake3:" + "9" * 64,
42:    r = build_safety_dry_run_report_from_correction_plan(
43:        correction_plan=cp,
44:        file_location_index=fli,

src/aletheia_forensis/operator/schemas/OperatorRunSchema_1.json
17:    "correction_plan_ids",
49:    "correction_plan_ids": {
70:      "required": ["doctor_report_ids", "correction_plan_ids", "model_hash", "advisory_retrieval_set_id"],
73:        "correction_plan_ids": { "type": "array", "items": { "type": "string" } },

src/aletheia_forensis/tests/test_dupe_mislabel_negative_hardfails.py
10:from aletheia_forensis.dupe_mislabel.correction_plan import (
11:    build_correction_plan,
13:    CorrectionPlanError,
31:        validate_artifact({"schema_version": "CorrectionPlanSchema:999"})
37:def test_build_correction_plan_hard_fails_if_not_dry_run():
44:    with pytest.raises(CorrectionPlanError, match="dry_run_only must be true"):
45:        build_correction_plan(
56:def test_build_correction_plan_hard_fails_if_approval_gate_disabled():
63:    with pytest.raises(CorrectionPlanError, match="requires_subsystem5_approval must be true"):
64:        build_correction_plan(
75:def test_build_correction_plan_hard_fails_if_reversibility_statement_missing():
81:    with pytest.raises(CorrectionPlanError, match="Missing reversibility_statement"):
82:        build_correction_plan(
93:def test_build_correction_plan_hard_fails_on_forbidden_action_type():
95:        action_type="DELETE",  # explicitly forbidden in correction_plan.py
99:    with pytest.raises(CorrectionPlanError, match="Forbidden action_type"):
100:        build_correction_plan(
111:def test_build_correction_plan_hard_fails_on_unsupported_action_type():
117:    with pytest.raises(CorrectionPlanError, match="Unsupported action_type"):
118:        build_correction_plan(

src/aletheia_forensis/operator/build.py
93:    cp_ids = sorted(run["correction_plan_ids"])
97:        "correction_plan_ids": sorted(run["determinism"]["correction_plan_ids"]),
110:        "correction_plan_ids": cp_ids,

src/aletheia_forensis/tests/test_dupe_mislabel_correction_plan_invariants.py
1:from aletheia_forensis.dupe_mislabel.correction_plan import (
2:    build_correction_plan,
39:    plan = build_correction_plan(

src/aletheia_forensis/operator/object.py
63:    correction_plan_ids: List[str]

src/aletheia_forensis/dev_file_location_index.py
9:from aletheia_forensis.evidence.file_location_index import FileLocationIndex
117:    import aletheia_forensis.evidence.file_location_index as mod
119:    fn = getattr(mod, "persist_file_location_index_immutable", None)
121:        fn = getattr(mod, "persist_file_location_index", None)
140:    ap = argparse.ArgumentParser(prog="aletheia_forensis.dev_file_location_index")
166:    print(f"file_location_index_id: {idx.file_location_index_id}")

src/aletheia_forensis/operator/tests/test_operator_run_binding.py
24:        "correction_plan_ids": [],
29:            "correction_plan_ids": [],
45:    run2["correction_plan_ids"] = []
46:    run2["determinism"]["correction_plan_ids"] = []

src/aletheia_forensis/operator/validate.py
87:    cp = run.get("correction_plan_ids", [])
90:        raise ValueError("OperatorRun doctor_report_ids and correction_plan_ids must be lists")
96:    _reject_path_like([x for x in cp if isinstance(x, str)], "OperatorRun.correction_plan_ids")

src/aletheia_forensis/dupe_mislabel/correction_plan.py
53:class CorrectionPlanError(ValueError):
57:def build_correction_plan(
76:        raise CorrectionPlanError("Violation: dry_run_only must be true")
78:        raise CorrectionPlanError("Violation: requires_subsystem5_approval must be true")
80:        raise CorrectionPlanError("Missing reversibility_statement")
86:            raise CorrectionPlanError(f"Forbidden action_type: {pi.action_type}")
88:            raise CorrectionPlanError(f"Unsupported action_type: {pi.action_type}")
92:                raise CorrectionPlanError(
132:        "schema_version": "CorrectionPlanSchema:1",
161:    "CorrectionPlanError",
162:    "build_correction_plan",

src/aletheia_forensis/evidence/file_location_index.py
53:    file_location_index_id: str
66:            "file_location_index_id": self.file_location_index_id,
94:        file_location_index_id = blake3_id(canonical_json_bytes(id_material))
99:            file_location_index_id=file_location_index_id,
107:        validate_schema_strict("file_location_index", obj.to_dict())
122:def persist_file_location_index(
127:    path = _object_path(evidence_store_root, index.file_location_index_id)
142:            validate_schema_strict("file_location_index", existing)
151:                    f"(file_location_index_id={index.file_location_index_id})"

src/aletheia_forensis/dupe_mislabel/persist.py
14:class CorrectionPlanPersistError(RuntimeError):
22:def correction_plan_path(evidence_store_root: Path, plan_id: str) -> Path:
26:        / "correction_plans"
32:def persist_correction_plan_immutable(
35:    correction_plan: Dict[str, Any],
43:    validate_artifact(correction_plan)
45:    plan_id = correction_plan.get("plan_id")
47:        raise CorrectionPlanPersistError("correction_plan.plan_id must be 'blake3:<hex>'")
49:    out_path = correction_plan_path(evidence_store_root, plan_id)
52:    data = canonical_json_bytes(correction_plan) + b"\n"
61:                raise CorrectionPlanPersistError("Existing CorrectionPlan is not valid JSON") from e
67:                raise CorrectionPlanPersistError("Existing CorrectionPlan is not canonical JSON")
70:                raise CorrectionPlanPersistError(
71:                    "IMMUTABILITY VIOLATION: CorrectionPlan exists with different bytes "

src/aletheia_forensis/dupe_mislabel/validate.py
23:    "CorrectionPlanSchema:1": "correction_plan.schema.json",
69:    if schema_version == "CorrectionPlanSchema:1":
70:        _validate_correction_plan_forbidden_ops(obj)
73:def _validate_correction_plan_forbidden_ops(plan: Dict[str, Any]) -> None:
85:            raise SchemaValidationError(f"CorrectionPlan forbidden action_type at plan_items[{i}]: {at!r}")
95:                        f"CorrectionPlan forbidden operation token in plan_items[{i}].{k}"

src/aletheia_forensis/safety/from_correction_plan.py
76:def build_safety_bundle_from_correction_plan(
78:    correction_plan: Dict[str, Any],
83:    if correction_plan.get("schema_version") != "CorrectionPlanSchema:1":
84:        raise ValueError("correction_plan must be CorrectionPlanSchema:1")
86:    upstream_plan_id = correction_plan.get("plan_id")
88:        raise ValueError("correction_plan.plan_id missing/invalid")
105:    plan_items = correction_plan.get("plan_items", [])
107:        raise ValueError("correction_plan.plan_items missing/invalid")
127:        raise ValueError("No valid plan steps derived from correction_plan.plan_items")
162:        "explanation": "Dry-run derived from dupe_mislabel CorrectionPlan. No execution performed.",

src/aletheia_forensis/tests/test_file_location_index.py
5:from aletheia_forensis.evidence.file_location_index import (
7:    persist_file_location_index,
11:def test_file_location_index_build_and_persist(tmp_path: Path) -> None:
22:    out = persist_file_location_index(
38:    out2 = persist_file_location_index(

src/aletheia_forensis/evidence/location_index.py
65:def build_file_location_index(
114:    obj["file_location_index_id"] = idx_id
117:    validate_schema_strict("file_location_index", obj)
121:def _object_path(evidence_store_root: Path, file_location_index_id: str) -> Path:
122:    shard = file_location_index_id.split(":", 1)[1][:2]
123:    return evidence_store_root / "location_index" / "blake3" / shard / f"{file_location_index_id}.json"
126:def persist_file_location_index_immutable(
131:    validate_schema_strict("file_location_index", obj)
133:    idx_id = obj.get("file_location_index_id")
135:        raise FileLocationIndexError("missing/invalid file_location_index_id")
149:                    f"(file_location_index_id={idx_id})"

src/aletheia_forensis/dupe_mislabel/schemas/correction_plan.schema.json
3:  "$id": "CorrectionPlanSchema:1",
4:  "title": "CorrectionPlanSchema:1",
22:    "schema_version": { "const": "CorrectionPlanSchema:1" },
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `54542f7b-935e-4198-bbe2-0bbbf4fe82ee`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "def (run_|build_|make_).*(cluster|duplicate|mislabel|pipeline)|PlanItemInput\\(|build_correction_plan\\(" src/aletheia_forensis/dupe_mislabel
src/aletheia_forensis/dupe_mislabel/duplicate_object.py
132:def build_duplicate_object(

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
96:def build_mislabel_object(

src/aletheia_forensis/dupe_mislabel/correction_plan.py
57:def build_correction_plan(

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
98:def build_duplicate_clusters(
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `a79adb8f-cc69-4eef-a0d1-306d86b4d83a`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput

print("build_duplicate_object:", inspect.signature(build_duplicate_object))
print("build_duplicate_clusters:", inspect.signature(build_duplicate_clusters))
print("build_mislabel_object:", inspect.signature(build_mislabel_object))
print("build_correction_plan:", inspect.signature(build_correction_plan))
print("PlanItemInput_fields:", getattr(PlanItemInput, "__annotations__", None))
PY
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/mislabel_object.py", line 7, in <module>
    from .identity_scope import derive_identity_scope_key
ModuleNotFoundError: No module named 'aletheia_forensis.dupe_mislabel.identity_scope'
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `8dbc5005-b1af-42f6-b2fb-fc35fa0afe72`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
rg -n "indentity_scope|identity_scope" src/aletheia_forensis/dupe_mislabel
src/aletheia_forensis/dupe_mislabel/duplicate_object.py
88:def derive_identity_scope(
99:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
180:    # identity_scope is always present in schema
182:    identity_scope_key: Optional[str] = None
183:    identity_scope_status: str = SCOPE_VALID
186:        identity_scope_key, identity_scope_status, scope_blockers = derive_identity_scope(
231:        if identity_scope_status != SCOPE_VALID:
294:        "identity_scope": {"identity_scope_key": identity_scope_key, "identity_scope_status": identity_scope_status},

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_object.schema.json
19:    "identity_scope",
71:    "identity_scope": {
74:      "required": ["identity_scope_key", "identity_scope_status"],
76:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
77:        "identity_scope_status": {

src/aletheia_forensis/dupe_mislabel/schemas/mislabel_object.schema.json
66:      "required": ["identity_object_id", "identity_stop_state", "identity_scope_key"],
81:        "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" }

src/aletheia_forensis/dupe_mislabel/mislabel_object.py
7:from .identity_scope import derive_identity_scope_key
113:    # policy lineage gate (for identity_scope_key derivation when RESOLVED)
137:    # Always include resolved_identity_ref.identity_scope_key field (nullable).
138:    identity_scope_key: Optional[str] = None
149:        scope = derive_identity_scope_key(
156:        identity_scope_key = scope.identity_scope_key
227:            "identity_scope_key": identity_scope_key,

src/aletheia_forensis/dupe_mislabel/schemas/duplicate_cluster.schema.json
14:    "identity_scope_key",
15:    "identity_scope_status",
36:    "identity_scope_key": { "type": ["string", "null"], "pattern": "^blake3:[0-9a-f]{64}$" },
37:    "identity_scope_status": {

src/aletheia_forensis/dupe_mislabel/indentity_scope.py
18:    identity_scope_key: Optional[str]
19:    identity_scope_status: str
23:def derive_identity_scope_key(
34:    identity_scope_key = HASH(identity_object_id || cut_descriptor_id)
49:            identity_scope_key=None,
50:            identity_scope_status=SCOPE_INV_POL,
56:            identity_scope_key=None,
57:            identity_scope_status=SCOPE_INV_ID,
63:            identity_scope_key=None,
64:            identity_scope_status=SCOPE_INV_ID,
70:            identity_scope_key=None,
71:            identity_scope_status=SCOPE_INV_CUT,
79:        identity_scope_key=scope_key,
80:        identity_scope_status=SCOPE_VALID,

src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
218:        identity_scope_key: Optional[str],
219:        identity_scope_status: str,
236:            "identity_scope_key": identity_scope_key,
237:            "identity_scope_status": identity_scope_status,
253:    # identity_scope_key is nullable; for Tier 1/2 clusters it is not used here => set None
260:            identity_scope_key=None,
261:            identity_scope_status=SCOPE_VALID,
303:            scope = e.get("identity_scope", {})
304:            scope_key = scope.get("identity_scope_key")
305:            scope_status = scope.get("identity_scope_status")
312:                    identity_scope_key=None,
313:                    identity_scope_status=str(scope_status) if scope_status else SCOPE_INV_ID,
342:                # note: identity_scope remains None for base confirmed cluster
370:                identity_scope_key=str(scope_key) if scope_key is not None else None,
371:                identity_scope_status=SCOPE_VALID,
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `d3bad32b-6591-40b2-aff0-1a80013537a1`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import aletheia_forensis.dupe_mislabel.mislabel_object as m
print("mislabel_object_import_ok:", m.__file__)
PY
mislabel_object_import_ok: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/mislabel_object.py
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `e6e3dedd-fda9-4bd5-a219-974cccaa44d2`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.mislabel_object import build_mislabel_object
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput

print("build_duplicate_object:", inspect.signature(build_duplicate_object))
print("build_duplicate_clusters:", inspect.signature(build_duplicate_clusters))
print("build_mislabel_object:", inspect.signature(build_mislabel_object))
print("build_correction_plan:", inspect.signature(build_correction_plan))
print("PlanItemInput_fields:", getattr(PlanItemInput, '__annotations__', None))
PY
build_duplicate_object: (*, policy_snapshot_id: 'str', evidence_snapshot_id: 'str', toolchain_manifest_id: 'str', file_a_id: 'str', file_b_id: 'str', tier: 'str', file_hash_a: 'Optional[str]' = None, file_hash_b: 'Optional[str]' = None, video_stream_hash_a: 'Optional[str]' = None, video_stream_hash_b: 'Optional[str]' = None, audio_stream_hash_a: 'Optional[str]' = None, audio_stream_hash_b: 'Optional[str]' = None, tier3: 'Optional[Tier3Inputs]' = None, identity_stop_state_a: 'str' = 'UNKNOWN', identity_stop_state_b: 'str' = 'UNKNOWN', identity_object_id: 'Optional[str]' = None, cut_descriptor_id: 'Optional[str]' = None, policy_lineage_compatible: 'bool' = True, evidence_ids: 'Optional[Sequence[str]]' = None) -> 'Dict[str, Any]'
build_duplicate_clusters: (*, policy_snapshot_id: 'str', evidence_snapshot_id: 'str', toolchain_manifest_id: 'str', duplicate_objects: 'Sequence[Dict[str, Any]]', policy: 'ClusterBuildPolicy') -> 'List[Dict[str, Any]]'
build_mislabel_object: (*, policy_snapshot_id: 'str', evidence_snapshot_id: 'str', toolchain_manifest_id: 'str', file_id: 'str', claimed_title: 'Optional[str]', claimed_year: 'Optional[int]', claimed_cut_descriptor: 'Optional[str]', claim_source: 'str', parse_confidence: 'str', claimed_evidence_ids: 'Optional[Sequence[str]]' = None, identity_object_id: 'Optional[str]', identity_stop_state: 'str', resolved: 'Optional[ResolvedIdentityView]', policy_lineage_compatible: 'bool', evidence_ids: 'Optional[Sequence[str]]' = None, notes: 'Optional[str]' = None) -> 'Dict[str, Any]'
build_correction_plan: (*, policy_snapshot_id: 'str', evidence_snapshot_ids: 'Sequence[str]', toolchain_manifest_id: 'str', plan_items: 'Sequence[PlanItemInput]', reversibility_statement: 'str', dry_run_only: 'bool' = True, requires_subsystem5_approval: 'bool' = True) -> 'Dict[str, Any]'
PlanItemInput_fields: {'action_type': 'str', 'target_file_id': 'str', 'proposed_path': 'Optional[str]', 'proposed_name': 'Optional[str]', 'duplicate_object_ids': 'Optional[Sequence[str]]', 'mislabel_object_ids': 'Optional[Sequence[str]]', 'evidence_ids': 'Optional[Sequence[str]]', 'preconditions': 'Optional[Sequence[str]]', 'reversal_recipe': 'str'}
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `9aa639d2-a1ac-488e-a6a4-4784630b68b1`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.object import persist_evidence_object
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.canonical import ClusterBuildPolicy
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact

# ---- config ----
MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path(__file__).resolve().parents[2]
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v1"  # dev-only stable ID
RUNTIME_EXTRACTOR_CFG = b"dev_movies_glue:local_fs:v1"

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    out: List[Path] = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in exts:
            out.append(p)
    return out

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

# ---- 0) preflight ----
if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# ---- 1) PolicySnapshot (idempotent) ----
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
PYint("dry_run_actions:", len(dry.get("actions") or []))index_id"))_EVIDENCE_DIR, correction_plan=cp)pproval before 
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
ImportError: cannot import name 'persist_evidence_object' from 'aletheia_forensis.evidence.object' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/object.py)
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `7ccaccaa-a5da-4d70-8951-efc96a764552`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.evidence.object as m

print("module:", m.__file__)
cands = []
for name in dir(m):
    if name.startswith("_"):
        continue
    obj = getattr(m, name)
    if callable(obj) and any(k in name.lower() for k in ("build","persist","save","write","object")):
        cands.append(name)

print("candidates:", cands)
for name in cands:
    fn = getattr(m, name)
    try:
        print(name, ":", inspect.signature(fn))
    except Exception as e:
        print(name, ": <no sig>", e)
PY
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/evidence/object.py
candidates: ['EvidenceObject', 'atomic_write_bytes', 'persist_evidence_object_immutable']
EvidenceObject : (schema_version: 'str', object_type: 'str', evidence_object_id: 'str', evidence_snapshot_id: 'str', policy_snapshot_id: 'str', file_hash: 'str', extractor_binary_hash: 'str', extractor_config_hash: 'str', file_size: 'Optional[int]' = None) -> None
atomic_write_bytes : (path: pathlib._local.Path, data: bytes) -> None
persist_evidence_object_immutable : (*, evidence_store_root: 'Path', obj: 'EvidenceObject') -> 'Path'
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `bc87e8a9-f8c7-4dd9-b731-0f9b5ebbc494`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.canonical import ClusterBuildPolicy
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact

# ---- config ----
MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v1"  # dev-only stable ID
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    out: List[Path] = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in exts:
            out.append(p)
    return out

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

# ---- 0) preflight ----
if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# ---- 1) PolicySnapshot (idempotent) ----
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
PYint("dry_run_actions:", len(dry.get("actions") or []))index_id"))_EVIDENCE_DIR, correction_plan=cp)pproval before 
Traceback (most recent call last):
  File "<stdin>", line 14, in <module>
ImportError: cannot import name 'ClusterBuildPolicy' from 'aletheia_forensis.dupe_mislabel.canonical' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/canonical.py)
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `ae825b6d-2567-443f-a2f5-325ac95ac800`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.dupe_mislabel.duplicate_cluster as dc

print("module:", dc.__file__)
print("has_ClusterBuildPolicy:", hasattr(dc, "ClusterBuildPolicy"))
if hasattr(dc, "ClusterBuildPolicy"):
    print("ClusterBuildPolicy:", dc.ClusterBuildPolicy)
    try:
        print("ClusterBuildPolicy_init:", inspect.signature(dc.ClusterBuildPolicy))
    except Exception as e:
        print("ClusterBuildPolicy_init: <no sig>", e)

print("public_names_sample:", [n for n in dir(dc) if not n.startswith("_")][:80])
PY
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dupe_mislabel/duplicate_cluster.py
has_ClusterBuildPolicy: True
ClusterBuildPolicy: <class 'aletheia_forensis.dupe_mislabel.duplicate_cluster.ClusterBuildPolicy'>
ClusterBuildPolicy_init: (allow_tier3_transitivity: 'bool' = False) -> None
public_names_sample: ['Any', 'BASIS_MIXED', 'BASIS_T1', 'BASIS_T2', 'BASIS_T3', 'CLUSTER_CONFIRMED', 'CLUSTER_POSSIBLE', 'CLUSTER_UNKNOWN', 'CONF_HIGH', 'CONF_MED', 'CONF_NONE', 'ClusterBuildPolicy', 'Dict', 'Iterable', 'List', 'Optional', 'SCOPE_INV_CUT', 'SCOPE_INV_ID', 'SCOPE_INV_POL', 'SCOPE_VALID', 'STATE_DUP', 'STATE_NOT', 'STATE_UNK', 'STOP_RESOLVED', 'STOP_UNKNOWN', 'Sequence', 'Set', 'TIER_1', 'TIER_2', 'TIER_3', 'Tuple', 'annotations', 'blake3_id_from_obj', 'build_duplicate_clusters', 'dataclass', 'datetime', 'timezone', 'validate_artifact']
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `1e99720c-aea1-4d55-b41e-c404931e40dd`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > /tmp/dev_movies_glue_v2.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters, ClusterBuildPolicy
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_artifact
from aletheia_forensis.util.canonical_json import canonical_json_bytes

MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v2"
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    return [p for p in sorted(root.rglob("*")) if p.is_file() and p.suffix.lower() in exts]

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

fli = persist_file_location_index(evidence_store_root=ROOT_EVIDENCE_DIR, media_root=MEDIA_ROOT)
PYTHONPATH=src ./.venv/bin/python /tmp/dev_movies_glue_v2.pyx_id"))_EVIDENCE_DIR, correction_plan=cp)pproval before 
Traceback (most recent call last):
  File "/tmp/dev_movies_glue_v2.py", line 16, in <module>
    from aletheia_forensis.schema.validate import validate_artifact
ImportError: cannot import name 'validate_artifact' from 'aletheia_forensis.schema.validate' (/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py)
(1)(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `df74a468-d5c3-4672-875b-15d146b7e6f4`

(1)(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python - <<'PY'
import inspect
import aletheia_forensis.schema.validate as sv

print("module:", sv.__file__)
cands=[]
for n in dir(sv):
    if n.startswith("_"):
        continue
    o=getattr(sv,n)
    if callable(o) and any(k in n.lower() for k in ("validate","schema","artifact","strict")):
        cands.append(n)

print("candidates:", cands)
for n in cands:
    fn=getattr(sv,n)
    try:
        print(n, ":", inspect.signature(fn))
    except Exception as e:
        print(n, ": <no sig>", e)
PY
module: /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/schema/validate.py
candidates: ['SchemaError', 'validate_schema_strict']
SchemaError : <no sig> no signature found for builtin type <class 'aletheia_forensis.schema.validate.SchemaError'>
validate_schema_strict : (schema_key: 'str', obj: 'Dict[str, Any]') -> 'None'
(deck@ExosSteamDeck aletheia-forensis)$ 

---

## Source user message `4e3a61e4-3bce-4eba-b5c8-3b0026d4d5b8`

(deck@ExosSteamDeck aletheia-forensis)$ cd /home/deck/ai-computer-diagnostician/aletheia-forensis

cat > /tmp/dev_movies_glue_v3.py <<'PY'
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.evidence.file_location_index import persist_file_location_index
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.dupe_mislabel.duplicate_object import build_duplicate_object
from aletheia_forensis.dupe_mislabel.duplicate_cluster import build_duplicate_clusters, ClusterBuildPolicy
from aletheia_forensis.dupe_mislabel.correction_plan import build_correction_plan, PlanItemInput
from aletheia_forensis.dupe_mislabel.validate import validate_artifact as validate_dupe_mislabel_artifact
from aletheia_forensis.runners.correction_plan_snapshot import persist_correction_plan_snapshot
from aletheia_forensis.runners.correction_dry_run import build_safety_dry_run_report_from_correction_plan
from aletheia_forensis.schema.validate import validate_schema_strict
from aletheia_forensis.util.canonical_json import canonical_json_bytes

MEDIA_ROOT = Path("/run/media/deck/20 TB/movies_test").resolve()
PROJECT_ROOT = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis").resolve()
ROOT_CONFIG_DIR = PROJECT_ROOT / "config"
ROOT_EVIDENCE_DIR = PROJECT_ROOT / "evidence_store"

TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_glue_v3"
EXTRACTOR_NAME = "dev_movies_glue_local_fs"
EXTRACTOR_CONFIG_BYTES = b"dev_movies_glue:local_fs:v1"
EXTRACTOR_BINARY_HASH = "blake3:" + ("0" * 64)
EXTRACTOR_CONFIG_HASH = "blake3:" + blake3_hash(EXTRACTOR_CONFIG_BYTES)

def iter_media_files(root: Path) -> List[Path]:
    exts = {".mkv", ".mp4", ".avi", ".mov", ".m4v"}
    return [p for p in sorted(root.rglob("*")) if p.is_file() and p.suffix.lower() in exts]

def blake3_file_streaming(p: Path) -> str:
    import blake3
    h = blake3.blake3()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "blake3:" + h.hexdigest()

if not MEDIA_ROOT.exists() or not MEDIA_ROOT.is_dir():
    raise SystemExit(f"media_root must be an existing directory: {MEDIA_ROOT}")

paths = iter_media_files(MEDIA_ROOT)
if not paths:
    raise SystemExit(f"No video files found under: {MEDIA_ROOT}")

# 1) PolicySnapshot
policy_rec = persist_policy_snapshot(
    root_config_dir=ROOT_CONFIG_DIR,
    schema_version="PolicySnapshotSchema:1",
    policy_obj={
        "policy_snapshot_version": "1.0",
        "expected_probes": [],
        "notes": f"dev_movies_glue: {MEDIA_ROOT}",
    },
)

PYTHONPATH=src ./.venv/bin/python /tmp/dev_movies_glue_v3.pyx_id"))_EVIDENCE_DIR, correction_plan=cp)pproval before 
media_root must be an existing directory: /run/media/deck/20 TB/movies_test
(1)(deck@ExosSteamDeck aletheia-forensis)$ 
