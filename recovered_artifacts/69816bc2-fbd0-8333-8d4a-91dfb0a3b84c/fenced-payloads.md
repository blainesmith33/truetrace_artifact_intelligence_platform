# Historical fenced payloads — 9e

Source: `TrueTrace/9e. AI Operator _ Library Doctor_69816bc2-fbd0-8333-8d4a-91dfb0a3b84c.md`

Source blob: `97fd7f9abadb6652e934bf9eeebc2b5ae8c8e735`

Mechanical fence pairing; not certified segmentation. Historical unsafe executor material is archival only.

## Source lines 1575–1578

```py
def _bucket_seconds(raw_seconds: float, bucket: int) -> int:
    return int(round(raw_seconds / bucket) * bucket)
```

## Source lines 1599–2384

```bash
cat > /tmp/dev_diagnosis_test.py <<'PY'
# src/aletheia_forensis/dev_diagnosis_test.py

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Tuple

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

_TOOLCHAIN_MANIFEST_ID = "toolchain_dev_diagnosis_test_v1"

_OPERATOR_SCOPE_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/OperatorScopeSchema_1.json"
_DOCTOR_REPORT_SCHEMA_ID = "https://aletheia-forensis/schemas/operator/DoctorReportSchema_1.json"

# Runtime bucketing for candidate grouping (seconds).
_RUNTIME_BUCKET_SECONDS = 10

# Weak episodic duration heuristic window (seconds).
# Diagnostic-only; does NOT assert identity.
_EPISODIC_WEAK_MIN_SECONDS = 18 * 60   # 18 minutes
_EPISODIC_WEAK_MAX_SECONDS = 90 * 60   # 90 minutes

# Episodic cluster heuristic:
# IMPORTANT HARDENING:
#  - Require >=3 files in a tight duration band to treat cluster as episodic-like.
#    This avoids false positives where a movie exists in two quality variants (common case).
#  - This still catches mini-series disc rips like your "V" case (3 disks).
_EPISODIC_CLUSTER_MIN_FILES = 3
_EPISODIC_CLUSTER_REL_TOL = 0.05  # 5%
_EPISODIC_CLUSTER_MIN_SECONDS = 10 * 60   # ignore tiny clips
_EPISODIC_CLUSTER_MAX_SECONDS = 12 * 60 * 60  # ignore absurd concatenations


def _iter_media_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _blake3_file_streaming(path: Path, chunk_size: int = 1024 * 1024) -> str:
    h = blake3()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return f"blake3:{h.hexdigest()}"


def _bucket_seconds(raw_seconds: float, bucket: int) -> int:
    # Deterministic "round half up" bucketing (avoid Python's ties-to-even round()).
    if bucket <= 0:
        raise ValueError("bucket must be > 0")
    if raw_seconds < 0:
        # durations should not be negative; keep deterministic behavior anyway
        q = raw_seconds / float(bucket)
        return int(q - 0.5) * bucket
    q = raw_seconds / float(bucket)
    return int(q + 0.5) * bucket


def _ffprobe_probe(path: Path) -> Dict[str, Any]:
    """
    Authoritative-derived probe (bytes -> ffprobe).
    Returns a dict with:
      - ok: bool
      - duration_raw: float|None
      - duration_rounded_seconds: int|None
      - format_tags: dict[str,str]
      - stream_tags: list[dict[str,str]]
      - chapters: list[dict]  (as returned by ffprobe)
      - errors: list[str]     (descriptive telemetry only)
    """
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        "-show_chapters",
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
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_not_found"],
        }

    if proc.returncode != 0:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_returncode_nonzero"],
        }

    try:
        payload = json.loads(proc.stdout)
    except Exception:
        return {
            "ok": False,
            "duration_raw": None,
            "duration_rounded_seconds": None,
            "format_tags": {},
            "stream_tags": [],
            "chapters": [],
            "errors": ["ffprobe_json_parse_failed"],
        }

    fmt = payload.get("format")
    if not isinstance(fmt, dict):
        fmt = {}

    # duration
    duration_raw: Optional[float]
    duration_rounded_seconds: Optional[int]
    try:
        duration_raw = float(fmt.get("duration"))
        if duration_raw <= 0:
            duration_raw = None
    except Exception:
        duration_raw = None

    if duration_raw is None:
        duration_rounded_seconds = None
    else:
        duration_rounded_seconds = int(round(duration_raw))

    # tags
    format_tags: Dict[str, str] = {}
    tags = fmt.get("tags")
    if isinstance(tags, dict):
        for k, v in tags.items():
            if isinstance(k, str) and v is not None:
                format_tags[k] = str(v)

    stream_tags: List[Dict[str, str]] = []
    streams = payload.get("streams")
    if isinstance(streams, list):
        for s in streams:
            if not isinstance(s, dict):
                continue
            st = s.get("tags")
            if isinstance(st, dict):
                out: Dict[str, str] = {}
                for k, v in st.items():
                    if isinstance(k, str) and v is not None:
                        out[k] = str(v)
                if out:
                    stream_tags.append(out)

    chapters = payload.get("chapters")
    if not isinstance(chapters, list):
        chapters = []

    return {
        "ok": True,
        "duration_raw": duration_raw,
        "duration_rounded_seconds": duration_rounded_seconds,
        "format_tags": format_tags,
        "stream_tags": stream_tags,
        "chapters": chapters,
        "errors": [],
    }


def _tags_indicate_episodic(format_tags: Dict[str, str], stream_tags: List[Dict[str, str]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative: only return True on explicit season/episode-style markers.
    """
    episodic_keys = {
        "season",
        "season_number",
        "episode",
        "episode_id",
        "episode_sort",
        "episode_number",
        "tvseason",
        "tvepisode",
        "tvepisodeid",
        "tvshow",
        "show",
        "series",
    }

    def _check_tag_dict(d: Dict[str, str]) -> Optional[str]:
        for k in d.keys():
            kl = k.strip().lower()
            if kl in episodic_keys:
                return f"tag_key:{k}"
        # accept "s01e02" in tag values (very conservative)
        for k, v in d.items():
            if not isinstance(v, str):
                continue
            vl = v.lower()
            for i in range(0, max(0, len(vl) - 5)):
                chunk = vl[i : i + 6]
                if (
                    len(chunk) == 6
                    and chunk[0] == "s"
                    and chunk[3] == "e"
                    and chunk[1:3].isdigit()
                    and chunk[4:6].isdigit()
                ):
                    return f"tag_value_sxxeyy:{k}"
        return None

    r = _check_tag_dict(format_tags)
    if r is not None:
        return True, r

    for st in stream_tags:
        r = _check_tag_dict(st)
        if r is not None:
            return True, r

    return False, None


def _chapters_indicate_episodic(chapters: List[Dict[str, Any]]) -> Tuple[bool, Optional[str]]:
    """
    Conservative heuristic:
      - If there are a small number of long chapters of similar duration, treat as episodic candidate.
      - Targets multi-episode-in-one-file cases while avoiding movies with many short chapters.
    """
    n = len(chapters)
    if n < 2:
        return False, None

    if n > 12:
        return False, None

    durs: List[float] = []
    for ch in chapters:
        if not isinstance(ch, dict):
            continue
        try:
            st = float(ch.get("start_time"))
            et = float(ch.get("end_time"))
        except Exception:
            continue
        dur = et - st
        if dur > 0:
            durs.append(dur)

    if len(durs) < 2:
        return False, None

    long = [d for d in durs if d >= 15 * 60]
    if len(long) < 2:
        return False, None

    long_sorted = sorted(long)
    mn = long_sorted[0]
    mx = long_sorted[-1]
    if mn <= 0:
        return False, None

    if (mx / mn) > 1.5:
        return False, None

    return True, f"chapters_long_similar:n={n},long={len(long)},min={mn:.1f},max={mx:.1f}"


def _duration_is_in_weak_episode_window(duration_raw: Optional[float]) -> Tuple[bool, Optional[str]]:
    """
    Weak single-file heuristic: typical TV episode duration window.
    """
    if duration_raw is None:
        return False, None
    if duration_raw < _EPISODIC_WEAK_MIN_SECONDS:
        return False, None
    if duration_raw > _EPISODIC_WEAK_MAX_SECONDS:
        return False, None
    return True, f"duration_weak_window:{duration_raw:.3f}s"


def _compute_episodic_cluster_members(duration_by_oid: Dict[str, float]) -> Dict[str, str]:
    """
    Returns mapping oid -> reason for oids that appear to be part of an "episodic cluster".

    Definition:
      - Consider only durations within [_EPISODIC_CLUSTER_MIN_SECONDS, _EPISODIC_CLUSTER_MAX_SECONDS]
      - Sort durations.
      - Any window of size >= _EPISODIC_CLUSTER_MIN_FILES where max <= min*(1+tol)
        marks all members in that window as cluster members.
    Deterministic.
    """
    items: List[Tuple[float, str]] = []
    for oid, dur in duration_by_oid.items():
        if dur is None:
            continue
        if dur < _EPISODIC_CLUSTER_MIN_SECONDS:
            continue
        if dur > _EPISODIC_CLUSTER_MAX_SECONDS:
            continue
        items.append((float(dur), oid))

    items.sort(key=lambda x: (x[0], x[1]))

    out: Dict[str, str] = {}
    n = len(items)
    tol = _EPISODIC_CLUSTER_REL_TOL

    j = 0
    for i in range(n):
        if j < i:
            j = i
        base = items[i][0]
        if base <= 0:
            continue

        max_allowed = base * (1.0 + tol)
        while j < n and items[j][0] <= max_allowed:
            j += 1

        window = items[i:j]
        if len(window) >= _EPISODIC_CLUSTER_MIN_FILES:
            dmin = window[0][0]
            dmax = window[-1][0]
            reason = f"duration_cluster:n={len(window)},rel_tol={tol:.3f},min={dmin:.3f},max={dmax:.3f}"
            for _, oid in window:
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

                bucket = _bucket_seconds(raw, _RUNTIME_BUCKET_SECONDS)
                duration_bucket_to_evidence_object_ids.setdefault(bucket, []).append(ev.evidence_object_id)
                duration_bucket_to_paths.setdefault(bucket, []).append(str(p))

                d_ok, d_reason = _duration_is_in_weak_episode_window(raw)
                if d_ok and d_reason is not None:
                    per_oid_weak_duration_window[ev.evidence_object_id] = d_reason

            if bool(probe.get("ok")):
                format_tags = probe.get("format_tags") if isinstance(probe.get("format_tags"), dict) else {}
                stream_tags = probe.get("stream_tags") if isinstance(probe.get("stream_tags"), list) else []
                chapters = probe.get("chapters") if isinstance(probe.get("chapters"), list) else []

                t_ok, t_reason = _tags_indicate_episodic(format_tags, stream_tags)
                c_ok, c_reason = _chapters_indicate_episodic(chapters)

                if t_ok and t_reason is not None:
                    per_oid_tags_reason[ev.evidence_object_id] = t_reason
                if c_ok and c_reason is not None:
                    per_oid_chapters_reason[ev.evidence_object_id] = c_reason

    # Compute cluster-based episodic members across the whole scan.
    cluster_members = _compute_episodic_cluster_members(duration_by_oid)

    # Build deterministic oid->path mapping for explanation only.
    oid_to_path: Dict[str, str] = {}
    for (_, _), p, oid in zip(files, paths, evidence_object_ids):
        oid_to_path[oid] = str(p)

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
PY

mv /tmp/dev_diagnosis_test.py src/aletheia_forensis/dev_diagnosis_test.py
```

## Source lines 2394–2398

```bash
# 1) Sanity check: confirm the bucket function changed (no ties-to-even round)
grep -n "def _bucket_seconds" -n src/aletheia_forensis/dev_diagnosis_test.py
sed -n '1,200p' src/aletheia_forensis/dev_diagnosis_test.py | sed -n 's/^.*_bucket_seconds/_bucket_seconds/p'
```

## Source lines 2400–2403

```bash
# 2) Run the full test suite (must stay green)
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 2405–2408

```bash
# 3) Re-run the live diagnosis harness (output should be identical in content)
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Source lines 2444–2450

```bash
# Find a plausible mounted media root
ls -la "/run/media/$USER" || true

# If you see the right mount name in that listing, rerun with the correct path, e.g.
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/$USER/<YOUR_MOUNT_NAME>/diagnosis_test"
```

## Source lines 2473–2478

```bash
# Show common mount roots + what is actually mounted
ls -la /run /run/media /media /mnt 2>/dev/null || true
mount | grep -E ' /run/media/| /media/| /mnt/' || true
df -h | grep -E '/run/media|/media|/mnt' || true
```

## Source lines 2483–2485

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/media/deck/<MOUNT_NAME>/diagnosis_test"
```

## Source lines 2488–2490

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/mnt/<MOUNT_NAME>/diagnosis_test"
```

## Source lines 2506–2511

```bash
# 1) Find where "20 TB" is mounted (if at all)
mount | grep -i "20 tb" || true
findmnt -rno TARGET,SOURCE,FSTYPE,LABEL | grep -i "20 tb" || true
lsblk -f | grep -i "20 tb" || true
```

## Source lines 2521–2523

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/path/to/local/diagnosis_test"
```

## Source lines 2543–2545

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20 TB/diagnosis_test"
```

## Source lines 2549–2552

```bash
ls -la "/run/media/deck/20 TB"
ls -la "/run/media/deck/20 TB/diagnosis_test"
```

## Source lines 2603–2630

```bash
cat > /tmp/test_dev_diagnosis_bucket_rounding.py <<'PY'
# tests/test_dev_diagnosis_bucket_rounding.py

from __future__ import annotations

from aletheia_forensis.dev_diagnosis_test import _bucket_seconds


def test_bucket_seconds_round_half_up_boundary_cases() -> None:
    # bucket=10, verify "half up" behavior at x.5 boundaries.
    # These cases would differ under Python's ties-to-even round().
    assert _bucket_seconds(5.0, 10) == 10    # 0.5 -> 1
    assert _bucket_seconds(25.0, 10) == 30   # 2.5 -> 3
    assert _bucket_seconds(45.0, 10) == 50   # 4.5 -> 5


def test_bucket_seconds_basic_cases() -> None:
    assert _bucket_seconds(0.0, 10) == 0
    assert _bucket_seconds(1.0, 10) == 0
    assert _bucket_seconds(9.9, 10) == 10
    assert _bucket_seconds(10.0, 10) == 10
    assert _bucket_seconds(14.9, 10) == 10
    assert _bucket_seconds(15.0, 10) == 20
PY

mv /tmp/test_dev_diagnosis_bucket_rounding.py tests/test_dev_diagnosis_bucket_rounding.py
```

## Source lines 2634–2637

```bash
PYTHONPATH=src .venv/bin/pytest -q tests/test_dev_diagnosis_bucket_rounding.py
PYTHONPATH=src .venv/bin/pytest -q
```

## Source lines 2651–2654

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
tree -a -I '__pycache__|.venv|.git'
```

## Source lines 2658–2660

```bash
tree -a -L 4 -I '__pycache__|.venv|.git'
```

## Source lines 2664–2666

```bash
tree -a -I '__pycache__|.venv|.git' > tree_snapshot.txt
```

## Source lines 3616–3620

```
Subsystem 9  →  Diagnose (DoctorReport)
Subsystem 10 →  Present & approve (UX / Praxis)
Subsystem 11 →  Execute corrections (Correction Engine)
```

## Source lines 3731–3733

```
Observe → Diagnose → Propose → Approve → Act → Verify
```

## Source lines 3737–3739

```
Observe → Diagnose → (STOP)
```

## Source lines 5092–5098

```bash
aletheia scan /run/media/deck/20TB
aletheia report
aletheia propose-fixes
aletheia approve fix_id_123
aletheia apply
```

## Source lines 5408–5410

```bash
sed -n '1,220p' src/aletheia_forensis/run_library.py
```

## Source lines 5858–5860

```
/home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 5864–5866

```bash
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Source lines 6471–6473

```bash
sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/fix_operator.py
```

## Source lines 6534–6536

```bash
sed -n '1,260p' /home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/run_library.py
```

## Source lines 6606–6609

```bash
mv /home/deck/ai-computer-diagnostician/aletheia-forensis/fix_operator.py \
   /home/deck/ai-computer-diagnostician/aletheia-forensis/fix_operator.UNSAFE_DISABLED.py
```

## Source lines 6621–6624

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
rg -n "PlanSchema_1|ApprovalRequestSchema_1|DryRunReportSchema_1|scope_lock|apply|quarantine|rename|move" src/aletheia_forensis/safety src/aletheia_forensis/operator src/aletheia_forensis/dupe_mislabel src/aletheia_forensis/archive src/aletheia_forensis/run_library.py
```

## Source lines 6778–6788

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis && \
ls -la src/aletheia_forensis/safety/schemas && \
echo "----" && \
python - <<'PY'
from pathlib import Path
p = Path("src/aletheia_forensis/safety/schemas")
for f in sorted(p.glob("*.json")):
    print(f.name)
PY
```

## Source lines 6977–6989

```
SUBSYSTEM 9 — OPERATOR / LIBRARY DOCTOR
ORIGINAL CHARTER (AUTHORITATIVE — LOCKED)

<PASTE THE FULL, VERBATIM SUBSYSTEM 9 CHARTER / SCOPE TEXT HERE>

Status:
LOCKED

Notes:
This charter governs Subsystem 9 behavior, scope, and authority.
No paraphrasing. No omissions.
```

## Source lines 7000–7026

```
SUBSYSTEM 9 — OPERATOR / LIBRARY DOCTOR
ORIGINAL CHARTER / SCOPE

STATUS: UNKNOWN (PINNED)

Explanation:
No formally locked Subsystem 9 charter text exists or can be located.
This UNKNOWN status is explicitly acknowledged and frozen.

Operational Scope (Authoritative for Implementation):
- Scan media library roots
- Persist EvidenceSnapshots and EvidenceObjects
- Run identity, duplicate, mislabel, episodic, and quality analysis
- Produce non-authoritative DoctorReports
- Produce Safety-gated correction Plans (rename, move, quarantine, delete)
- Require explicit human approval before any filesystem mutation
- Execute approved Plans deterministically
- Terminate through Subsystem 6 governance

Constraints:
- No silent mutations
- No advisory authority
- No bypass of Safety or Termination subsystems

This UNKNOWN is accepted and does not block Subsystem 9f implementation.
```

## Source lines 7047–7049

```
.
```
