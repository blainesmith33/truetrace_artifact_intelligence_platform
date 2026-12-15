# Alternate branch versions

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9c. AI Operator _ Library Doctor_698142ae-1348-8325-a8dc-ec2072d57b46.raw.json` (blob `ff3e9a55800759c7b45f09c4748e8dfe508acd82`); Markdown blob `2f8062b637f6067ea95547f26aed3900f1da4d86`. Historical evidence only, not new authorization or runtime certification.

Off-active-branch messages are not established as adopted.

## assistant `40327816-1f18-4383-9130-674204a4c568`

Acknowledged — you replaced the duplicate pair with a **misnamed TV episode** in the test folder specifically so Subsystem 9b can lock down **misnaming/mislabel detection** (TV episode labeled as a movie), and that’s now part of what this harness must catch.

Next step will target that: add an **IO-free, authoritative-derived** “TV_EPISODE_MISNAMED_AS_MOVIE” (or similar) finding, driven by bytes-derived probes (e.g., ffprobe stream metadata), with **descriptive paths only in explanation**, and make the harness verification expect it when present.

---

## assistant `50a45fd8-7413-4de3-a0ee-f0dc54b4ef96`

Understood. I will run **step-by-step, one at a time**, with **no questions after every response**, and I’ll only stop to ask if I truly cannot proceed without a missing fact. Suggestions are allowed **only when they are legitimate hardening candidates**, not tangents.

### Step 1 — Fix runtime finding suppression (minimal, deterministic)

**Problem (directly evidenced by code):**  
`ffprobe_available` is treated as a **global kill-switch**. If ffprobe fails for *any* file, `POSSIBLE_SAME_RUNTIME` is suppressed for *all* files, even when runtime exists for the relevant pair.

**Hardening change:**  
Make ffprobe availability **per-file**, not global. Emit runtime findings for any runtime group that exists; optionally emit a separate INFO/WARNING if some files lacked runtime.

**Concrete change (in `src/aletheia_forensis/dev_movies_test.py` only):**
- Remove global `ffprobe_available` toggling based on any `sec is None`
- Track missing-runtime cases separately (optional for explanation only)
- Pass `ffprobe_available=True` iff ffprobe exists on system, not iff every file succeeded

#### Exact edits to apply
In `main()`:

1) Replace:
```python
ffprobe_available = True
```
with:
```python
ffprobe_available = True  # means ffprobe tool exists; not “every file succeeded”
missing_runtime_oids: List[str] = []
missing_runtime_paths: List[str] = []
```

2) Replace this block:
```python
sec = _ffprobe_duration_seconds(p)
if sec is None:
    ffprobe_available = False
else:
    duration_seconds_to_evidence_object_ids.setdefault(sec, []).append(ev_obj.evidence_object_id)
    duration_seconds_to_paths.setdefault(sec, []).append(str(p))
```

with:
```python
sec = _ffprobe_duration_seconds(p)
if sec is None:
    # Do not globally disable; just record missing runtime for explanation.
    missing_runtime_oids.append(ev_obj.evidence_object_id)
    missing_runtime_paths.append(str(p))
else:
    duration_seconds_to_evidence_object_ids.setdefault(sec, []).append(ev_obj.evidence_object_id)
    duration_seconds_to_paths.setdefault(sec, []).append(str(p))
```

3) Change `_ffprobe_duration_seconds` to return a sentinel that distinguishes:
- **ffprobe missing** (tool absent) vs
- **ffprobe ran but no duration**

Right now it returns `None` for both. Minimal hardening is to detect tool absence once.

At the top-level, add:

```python
def _ffprobe_exists() -> bool:
    try:
        subprocess.run(["ffprobe", "-version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        return True
    except FileNotFoundError:
        return False
```

Then, before the file loop:
```python
ffprobe_available = _ffprobe_exists()
```

And inside the loop:
```python
sec = _ffprobe_duration_seconds(p) if ffprobe_available else None
...
```

This preserves determinism: same environment/toolchain_manifest_id => same outputs.

---

### Step 1b — Add one regression test (single test, no harness dependence)

Goal: prove we can emit **both** findings in one report when:
- duplicates exist by file_hash
- runtime group exists for two different file_hash values

This test should construct the doctor via `_make_doctor` with synthetic maps:
- `file_hash_to_paths` has one hash with 2 paths
- `duration_seconds_to_evidence_object_ids` has one sec with 2 distinct oids
- `ffprobe_available=True`

and assert:
- findings contain both `DUPLICATE_CONTENT` and `POSSIBLE_SAME_RUNTIME`
- `len(findings) == 2` (or `>=2` if NO_ISSUES can’t occur)

If you paste the current operator tests file that fits best (likely `src/aletheia_forensis/operator/tests/test_operator_doctor_report_persist.py` or similar), I’ll give you the **full-file replacement** with exactly one new test added.

---

## assistant `51a1cec0-ce32-4f83-85db-67ad649be89c`

It **did** do the work — you just replaced the harness with a **minimal “verification-only” surface**, so it no longer prints the big progress banner.

Two concrete facts prove it ran the full pipeline:

1) `doctor_findings_verified: ...` can only happen **after**:
   - `run_operator(...)` ran
   - `persist_doctor_report(...)` wrote a file
   - the harness re-opened that file and `validate_doctor_report_dict(...)` passed
   - the assertions succeeded

2) If any earlier step failed (policy snapshot, evidence snapshot, evidence objects, report build/validate/persist), you would have crashed before that line.

So: it ran; it just **stopped printing** the descriptive stuff.

---

## Next hardening step (single)
Restore the descriptive banner prints **without reintroducing redundancy**, and keep the new verification line as the final line.

You want both:
- full “DEV_MOVIES_TEST_OK” visibility (paths, hashes, ids) **for human UX**
- deterministic “verified” line **for regression gating**

**Paste your current `src/aletheia_forensis/dev_movies_test.py`** (the current minimal one you’re running now), and I’ll give you a **full-file replacement** that:
- restores the earlier banner output you had
- keeps the post-persist verification block
- keeps stdout free of duplicate “second finding surfaces” (no separate WARNING spam)
- ends with the single stable `doctor_findings_verified:` line

---

## user `5c454099-c5bd-4b85-a67d-9ec524eb2022`

you never acknowledged the fact that I said I put a tv show episode in here to fix the mis-naming issue.

---

## user `68d6127a-3827-468c-8352-38477a629270`

unless it's a hardening step that "could" exist, then I'm open to suggestions. I just don't need you asking me a question after EVERY one of your responses. I think you should have a pretty firm understanding of how serious of coding I'm doing here, the level of security, how locked down EVERYTHING is. I just need you to keep going until things are done, just one at a time, and I usually say something like "STEP BY STEP, ONE AT A TIME" because you NEVER remember that.

---

## assistant `99cd1b39-0f33-44e4-a060-7eddfe70cf95`

Understood. Here’s a **full replacement** for `src/aletheia_forensis/dev_movies_test.py` that:

- keeps the harness **deterministic**
- keeps **descriptive paths** as explanation-only
- uses **ffprobe-derived container metadata** (bytes-derived) to flag **episodic / TV-like content** as a **possible mislabel**
- updates the **post-persist verification** so it derives expected finding codes from the dataset (authoritative-derived), not from hardcoded assumptions

This will let your new dataset produce findings for:
- **same-movie different-quality candidates** (via runtime bucket collision across different hashes) if they land in the same bucket
- **possible TV episode content** (via ffprobe tags) as a mislabel signal
- otherwise baseline `NO_ISSUES_DETECTED`

---

## FULL FILE REPLACEMENT
**`src/aletheia_forensis/dev_movies_test.py`**

```python
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Tuple

from blake3 import blake3

from aletheia_forensis.core.hashing import blake3_hash
from aletheia_forensis.evidence.object import EvidenceObject, persist_evidence_object_immutable
from aletheia_forensis.evidence.snapshot import persist_evidence_snapshot
from aletheia_forensis.operator.build import build_doctor_report
from aletheia_forensis.operator.runner import run_operator
from aletheia_forensis.operator.validate import validate_doctor_report_dict
from aletheia_forensis.policy.snapshot_store import persist_policy_snapshot
from aletheia_forensis.runners.operator_reports import persist_doctor_report


_VIDEO_EXTS = {
    ".mkv",
    ".mp4",
    ".avi",
    ".mov",
    ".m4v",
    ".wmv",
    ".flv",
    ".webm",
}

# Fixed, deterministic dev-only toolchain manifest id for this harness (non-path-like).
_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_movies_test_v1"

# Operator schema constants (must match schemas).
_OPERATOR_SCOPE_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"

# Runtime bucketing for candidate grouping (seconds).
_RUNTIME_BUCKET_SECONDS = 10

# Finding codes used by this harness doctor.
_FC_DUPLICATE = "DUPLICATE_CONTENT"
_FC_RUNTIME = "POSSIBLE_SAME_RUNTIME"
_FC_EPISODIC = "POSSIBLE_EPISODIC_CONTENT_MISLABEL"
_FC_NONE = "NO_ISSUES_DETECTED"


def _iter_media_files(root: Path) -> Iterable[Path]:
    """
    Deterministic traversal:
    - Walk directory tree
    - Sort directories and files
    - Yield only known video extensions
    """
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _blake3_file_streaming(path: Path, chunk_size: int = 1024 * 1024) -> str:
    """
    Deterministic streaming BLAKE3 hash of file contents.
    Returns: "blake3:<hex>"
    """
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return f"blake3:{h.hexdigest()}"


def _lower_keys(d: Mapping[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for k, v in d.items():
        if isinstance(k, str):
            out[k.strip().lower()] = v
    return out


def _ffprobe_probe(path: Path) -> Dict[str, Any]:
    """
    Derive metadata from bytes via ffprobe (authoritative-derived).

    Returns dict with:
      - ok: bool
      - duration_raw: float|None
      - duration_rounded: int|None   (rounded seconds)
      - tags: Dict[str, Any]        (format tags, lowercased keys)
    """
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            text=True,
        )
    except FileNotFoundError:
        return {"ok": False, "duration_raw": None, "duration_rounded": None, "tags": {}}

    if proc.returncode != 0:
        return {"ok": False, "duration_raw": None, "duration_rounded": None, "tags": {}}

    try:
        payload = json.loads(proc.stdout)
    except Exception:
        return {"ok": False, "duration_raw": None, "duration_rounded": None, "tags": {}}

    fmt = payload.get("format") if isinstance(payload, dict) else None
    if not isinstance(fmt, dict):
        return {"ok": False, "duration_raw": None, "duration_rounded": None, "tags": {}}

    # Duration (format.duration)
    dur_raw: float | None = None
    dur_round: int | None = None
    try:
        dur_raw = float(fmt.get("duration"))
        if dur_raw > 0:
            dur_round = int(round(dur_raw))
        else:
            dur_raw = None
    except Exception:
        dur_raw = None
        dur_round = None

    # Tags: bytes-derived container metadata; treat as authoritative-derived.
    tags = fmt.get("tags")
    if isinstance(tags, dict):
        tags_lc = _lower_keys(tags)
    else:
        tags_lc = {}

    return {"ok": True, "duration_raw": dur_raw, "duration_rounded": dur_round, "tags": tags_lc}


def _bucket_seconds(raw_seconds: float, bucket: int) -> int:
    return int(round(raw_seconds / bucket) * bucket)


def _looks_episodic(tags_lc: Mapping[str, Any]) -> bool:
    """
    Conservative episodic-content heuristic based ONLY on ffprobe-derived tags.

    This does NOT assert identity or correctness — it only flags that the container
    metadata resembles episodic TV content (season/episode/show markers).
    """
    # Strong keys commonly present for episodic media:
    strong_keys = {
        "season_number",
        "episode_sort",
        "episode_id",
        "episode_number",
        "tvshow",
        "show",
        "show_name",
        "series",
        "series_name",
    }
    if any(k in tags_lc for k in strong_keys):
        return True

    # Sometimes tags embed "SxxEyy" in the title field; still bytes-derived.
    title = tags_lc.get("title")
    if isinstance(title, str):
        t = title.lower()
        # minimal pattern check without regex to avoid surprises
        # (we just look for 's' then digits then 'e' then digits)
        for i in range(len(t) - 4):
            if t[i] == "s" and t[i + 1 : i + 3].isdigit() and "e" in t[i + 3 : i + 6]:
                return True

    return False


def _make_doctor(
    *,
    evidence_snapshot_id: str,
    policy_snapshot_id: str,
    toolchain_manifest_id: str,
    operator_scope: Dict[str, Any],
    input_artifact_ids: List[str],
    inputs: List[Dict[str, Any]],
    file_hash_to_evidence_object_ids: Dict[str, List[str]],
    file_hash_to_paths: Dict[str, List[str]],  # descriptive only
    duration_bucket_to_evidence_object_ids: Dict[int, List[str]],
    duration_bucket_to_paths: Dict[int, List[str]],  # descriptive only
    evidence_object_id_to_file_hash: Dict[str, str],
    evidence_object_id_to_tags: Dict[str, Dict[str, Any]],
    ffprobe_available: bool,
    runtime_bucket_seconds: int,
) -> Callable[[Mapping[str, Any]], Mapping[str, Any]]:
    """
    Pure, IO-free doctor that emits a schema-valid DoctorReport dict.

    Authoritative decisions:
      - DUPLICATE_CONTENT: file_hash (bytes) => EvidenceObject IDs
      - POSSIBLE_SAME_RUNTIME: runtime bucket (ffprobe bytes-derived) where >1 file_hash
      - POSSIBLE_EPISODIC_CONTENT_MISLABEL: episodic-like ffprobe tags (bytes-derived)

    Descriptive explanation only:
      - filesystem paths
    """

    def doctor(_: Mapping[str, Any]) -> Mapping[str, Any]:
        findings: List[Dict[str, Any]] = []

        # 1) Exact duplicates (authoritative by file_hash)
        dup_hashes = [h for h, ps in file_hash_to_paths.items() if len(ps) > 1]
        for h in sorted(dup_hashes):
            oids = sorted(set(file_hash_to_evidence_object_ids.get(h, [])))
            path_lines = "\n".join(f" - {p}" for p in sorted(file_hash_to_paths[h]))
            findings.append(
                {
                    "finding_code": _FC_DUPLICATE,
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

        # 2) Possible same-movie candidates by runtime bucket (authoritative-derived from bytes)
        if ffprobe_available:
            runtime_candidates: List[Tuple[int, List[str]]] = []
            for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
                oids = sorted(set(oids_any))
                if len(oids) <= 1:
                    continue

                hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
                hashes.discard(None)
                if len(hashes) <= 1:
                    continue

                runtime_candidates.append((bucket_sec, oids))

            for bucket_sec, oids in sorted(runtime_candidates, key=lambda x: x[0]):
                path_lines = "\n".join(
                    f" - {p}" for p in sorted(duration_bucket_to_paths.get(bucket_sec, []))
                )
                findings.append(
                    {
                        "finding_code": _FC_RUNTIME,
                        "severity": "WARNING",
                        "stop_state": "UNKNOWN_PENDING",
                        "authoritative_refs": oids,
                        "recommended_action": "RUN_IDENTITY_AND_QUALITY_PIPELINE",
                        "explanation": (
                            "Multiple distinct EvidenceObjects fall into the same ffprobe-derived runtime bucket "
                            "but differ by bytes (different file_hash). This may indicate multiple encodes of the "
                            "same title, or a coincidental runtime match. This finding does NOT assert identity.\n"
                            f"runtime_bucket_seconds: {bucket_sec} (bucket_size={runtime_bucket_seconds})\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        # 3) Possible episodic content (ffprobe tags suggest TV episode)
        # This is a mislabel *signal*, not a claim of identity/correctness.
        if ffprobe_available:
            episodic_oids: List[str] = []
            episodic_paths: List[str] = []
            for h, ps in file_hash_to_paths.items():
                # pick all oids for this hash; note: could be duplicates (same oid reused)
                for oid in file_hash_to_evidence_object_ids.get(h, []):
                    tags = evidence_object_id_to_tags.get(oid, {})
                    if _looks_episodic(tags):
                        episodic_oids.append(oid)
                        # descriptive paths for this hash
                        episodic_paths.extend(ps)

            episodic_oids = sorted(set(episodic_oids))
            episodic_paths = sorted(set(episodic_paths))

            if episodic_oids:
                path_lines = "\n".join(f" - {p}" for p in episodic_paths)
                findings.append(
                    {
                        "finding_code": _FC_EPISODIC,
                        "severity": "ACTIONABLE",
                        "stop_state": "BLOCKED_HUMAN",
                        "authoritative_refs": episodic_oids,
                        "recommended_action": "REVIEW_MISLABEL",
                        "explanation": (
                            "ffprobe-derived container metadata includes episodic/TV-like tags "
                            "(season/episode/show markers). This is a mislabel *signal* only; it does NOT "
                            "assert title identity.\n"
                            f"paths:\n{path_lines}"
                        ),
                    }
                )

        # Baseline finding so the report is never empty (keeps harness stable).
        if not findings:
            findings.append(
                {
                    "finding_code": _FC_NONE,
                    "severity": "INFO",
                    "stop_state": "RESOLVED",
                    "authoritative_refs": [evidence_snapshot_id],
                    "explanation": (
                        "No duplicate bytes detected, no runtime-bucket candidates detected, "
                        "and no episodic-content tags detected."
                        + (" (ffprobe unavailable; tag/runtime checks skipped.)" if not ffprobe_available else "")
                    ),
                }
            )

        report: Dict[str, Any] = {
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
        prog="dev_movies_test",
        description="Persist PolicySnapshot + EvidenceSnapshot + EvidenceObjects for a test movie folder.",
    )
    parser.add_argument(
        "movies_root",
        type=str,
        help="Path to your movies_test/ folder (or any small test folder).",
    )
    args = parser.parse_args(argv)

    movies_root = Path(args.movies_root).expanduser().resolve()
    if not movies_root.exists() or not movies_root.is_dir():
        raise SystemExit(f"movies_root must be an existing directory: {movies_root}")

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
            "notes": f"dev_movies_test: {movies_root}",
        },
    )

    # 2) Extractor provenance (local filesystem scanner)
    extractor_config_bytes = b"dev_movies_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_movies_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    # 3) Enumerate files and compute hashes (deterministic traversal)
    files: List[Tuple[str, int]] = []
    paths: List[Path] = []
    by_hash: Dict[str, List[str]] = {}

    for p in _iter_media_files(movies_root):
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))

    if not files:
        raise SystemExit(f"No video files found under: {movies_root}")

    # 4) EvidenceSnapshot (idempotent)
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects (immutable, idempotent on content)
    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}
    evidence_object_id_to_file_hash: Dict[str, str] = {}

    duration_bucket_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_bucket_to_paths: Dict[int, List[str]] = {}

    # bytes-derived tag store for episodic detection
    evidence_object_id_to_tags: Dict[str, Dict[str, Any]] = {}
    episodic_oids_surface: List[str] = []

    # Debug surface for ffprobe (descriptive output only).
    ffprobe_rows: List[Tuple[str, float, int]] = []
    ffprobe_available = shutil.which("ffprobe") is not None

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
            meta = _ffprobe_probe(p)
            tags = meta.get("tags") if isinstance(meta, dict) else {}
            tags_lc = tags if isinstance(tags, dict) else {}
            evidence_object_id_to_tags[ev.evidence_object_id] = dict(tags_lc)

            dur_raw = meta.get("duration_raw")
            dur_round = meta.get("duration_rounded")
            if isinstance(dur_raw, (int, float)) and isinstance(dur_round, int):
                ffprobe_rows.append((str(p), float(dur_raw), int(dur_round)))
                bucket = _bucket_seconds(float(dur_raw), _RUNTIME_BUCKET_SECONDS)
                duration_bucket_to_evidence_object_ids.setdefault(bucket, []).append(ev.evidence_object_id)
                duration_bucket_to_paths.setdefault(bucket, []).append(str(p))

            if _looks_episodic(tags_lc):
                episodic_oids_surface.append(ev.evidence_object_id)

    # Determine expected finding codes from authoritative-derived conditions.
    expected_codes: List[str] = []

    any_duplicate = any(len(ps) > 1 for ps in by_hash.values())
    if any_duplicate:
        expected_codes.append(_FC_DUPLICATE)

    any_runtime_candidate = False
    if ffprobe_available:
        for bucket_sec, oids_any in duration_bucket_to_evidence_object_ids.items():
            oids = sorted(set(oids_any))
            if len(oids) <= 1:
                continue
            hashes = {evidence_object_id_to_file_hash.get(oid) for oid in oids}
            hashes.discard(None)
            if len(hashes) > 1:
                any_runtime_candidate = True
                break
    if any_runtime_candidate:
        expected_codes.append(_FC_RUNTIME)

    any_episodic = bool(sorted(set(episodic_oids_surface)))
    if ffprobe_available and any_episodic:
        expected_codes.append(_FC_EPISODIC)

    if not expected_codes:
        expected_codes.append(_FC_NONE)

    expected_codes = sorted(expected_codes)

    # Deterministic stdout telemetry surface (regression gate)
    print("DEV_MOVIES_TEST_OK")
    print("movies_root:", str(movies_root))
    print("policy_snapshot_id:", policy_rec.policy_snapshot_id)
    print("evidence_snapshot_id:", snap["evidence_snapshot_id"])
    print("toolchain_manifest_id:", _TOOLCHAIN_MANIFEST_ID)
    print("num_files:", len(files))
    print("files (path | size | file_hash):")
    for (file_hash, size), p in zip(files, paths):
        print(f" - {p} | {size} | {file_hash}")

    print("ffprobe_available:", bool(ffprobe_available))
    if ffprobe_available:
        print("ffprobe_durations (path | raw_seconds | rounded_seconds):")
        for path_s, raw_s, sec_s in sorted(ffprobe_rows, key=lambda x: x[0]):
            print(f" - {path_s} | {raw_s} | {sec_s}")

        episodic_oids_dbg = sorted(set(episodic_oids_surface))
        print("ffprobe_episodic_oids:", len(episodic_oids_dbg))
        for oid in episodic_oids_dbg:
            print(" -", oid)

    # 6) Operator doctor report (IO-free)
    operator_scope = {
        "schema_id": _OPERATOR_SCOPE_SCHEMA_ID,
        "schema_version": "1.0",
        "identity_scope_ids": ["identity_scope_dev_movies_test"],
        "allowed_issue_types": ["DUPLICATE", "QUALITY_DIVERGENCE", "MISLABEL"],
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
        file_hash_to_paths=by_hash,  # descriptive only
        duration_bucket_to_evidence_object_ids=duration_bucket_to_evidence_object_ids,
        duration_bucket_to_paths=duration_bucket_to_paths,  # descriptive only
        evidence_object_id_to_file_hash=evidence_object_id_to_file_hash,
        evidence_object_id_to_tags=evidence_object_id_to_tags,
        ffprobe_available=ffprobe_available,
        runtime_bucket_seconds=_RUNTIME_BUCKET_SECONDS,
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

    # Deterministic post-persist verification (hardening)
    loaded = json.loads(report_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)

    codes = sorted(f["finding_code"] for f in loaded["findings"])
    assert codes == expected_codes

    print("doctor_findings_verified:", ",".join(codes))


if __name__ == "__main__":
    main()
```

---

### What you should see on the next run
Given your dataset is now: **two Adjustment Bureau encodes + one episodic TV file**, you should end with something like:

- `doctor_findings_verified: POSSIBLE_EPISODIC_CONTENT_MISLABEL` **plus** maybe `POSSIBLE_SAME_RUNTIME` **only if** the two encodes land in the same 10-second bucket (they might not; depends on your actual episode file too).

If you want “same movie, different quality” to reliably trigger even when runtimes differ by a few seconds, the *next* hardening step would be tightening/loosening `_RUNTIME_BUCKET_SECONDS` or switching to a tolerance-based grouping — but run this version first so we can see exactly what your current data produces.

---

## user `e2fee0a3-3266-4cfa-8acb-973eb168622b`

you might as well give me a whole new one before I run the test again... go for it

---

## user `ec2d2f56-6b0a-4009-998d-377d15907856`

(1)(deck@steamdeck aletheia-forensis)$ PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
doctor_findings_verified: DUPLICATE_CONTENT,POSSIBLE_SAME_RUNTIME
(deck@steamdeck aletheia-forensis)$  

but it didn't do anything?
