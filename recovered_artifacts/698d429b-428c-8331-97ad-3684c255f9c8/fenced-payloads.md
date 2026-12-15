# Conversation 9o — AI Operator / Library Doctor

Source: `TrueTrace/9o. AI Operator _ Library Doctor_698d429b-428c-8331-97ad-3684c255f9c8.md`
Source blob: `35570f575783053e99f9f6fbc07c1ef1071c9705`

Historical evidence; not current implementation authority. Line references are 1-based.

## Complete payload — Assistant, lines 924–926

```
[123 / 4812] Processing: <path>
```

## Complete payload — Assistant, lines 929–931

```
{"index":123,"total":4812,"file":"...","stage":"hashing"}
```

## Complete payload — Assistant, lines 1052–1054

```bash
PYTHONUNBUFFERED=1 PYTHONPATH=src ./.venv/bin/python -u src/aletheia_forensis/dev_diagnosis_test.py ...
```

## Complete payload — Assistant, lines 1071–1075

```python
import sys
import time
import itertools
```

## Complete payload — Assistant, lines 1078–1080

```python
import resource
```

## Complete payload — Assistant, lines 1084–1131

```python
_SPINNER = itertools.cycle("|/-\\")

def _now() -> float:
    return time.time()

def _mem_mib() -> str:
    # ru_maxrss: KiB on Linux, bytes on macOS. Steam Deck = Linux.
    try:
        kb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        mib = kb / 1024.0
        return f"{mib:,.1f} MiB"
    except Exception:
        return "?"

class _Progress:
    def __init__(self, *, total: int | None, every: int = 1, show_mem_every: int = 25) -> None:
        self.total = total
        self.every = max(1, every)
        self.show_mem_every = max(1, show_mem_every)
        self.i = 0
        self.stage = "init"
        self.last_line_t = 0.0

    def set_stage(self, stage: str) -> None:
        self.stage = stage

    def tick(self, path: str) -> None:
        self.i += 1
        if (self.i % self.every) != 0:
            return

        spin = next(_SPINNER)
        total_s = str(self.total) if self.total is not None else "?"
        mem_s = _mem_mib() if (self.i % self.show_mem_every) == 0 else ""
        # Single-line “live” update.
        line = f"\r{spin} [{self.i}/{total_s}] {self.stage}: {path}"
        if mem_s:
            line += f"  mem={mem_s}"
        # Pad to reduce leftover chars from previous longer line.
        line = line[:4000]  # avoid ridiculous paths spamming
        sys.stdout.write(line + " " * 10)
        sys.stdout.flush()

    def done(self) -> None:
        sys.stdout.write("\n")
        sys.stdout.flush()
```

## Complete payload — Assistant, lines 1137–1158

```python
progress = _Progress(total=None, every=1)

for path in iter_video_files(...):   # IMPORTANT: generator, not list
    progress.set_stage("hash")
    progress.tick(str(path))

    # hashing...
    # persist evidence object...
    progress.set_stage("persist_evidence")
    progress.tick(str(path))

    # snapshot...
    progress.set_stage("snapshot")
    progress.tick(str(path))

    # operator run...
    progress.set_stage("operator")
    progress.tick(str(path))

progress.done()
```

## Complete payload — Assistant, lines 1166–1174

```python
def count_video_files(root: Path) -> int:
    n = 0
    for dirpath, dirnames, filenames in os.walk(root):
        for name in filenames:
            if Path(name).suffix.lower() in _VIDEO_EXTS:
                n += 1
    return n
```

## Complete payload — Assistant, lines 1178–1181

```python
total = count_video_files(media_root)
progress = _Progress(total=total, every=1)
```

## Complete payload — Assistant, lines 1229–1231

```
from operator import eq
```

## Complete payload — Assistant, lines 1235–1237

```
src/aletheia_forensis/operator/__init__.py
```

## Complete payload — Assistant, lines 1252–1254

```
PYTHONPATH=src
```

## Complete payload — Assistant, lines 1260–1262

```
aletheia_forensis/operator/
```

## Complete payload — Assistant, lines 1274–1277

```
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test ...
```

## Complete payload — Assistant, lines 1291–1293

```
./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test
```

## Complete payload — Assistant, lines 1297–1299

```
pip install -e .
```

## Complete payload — Assistant, lines 1331–1333

```
python -m aletheia_forensis.dev_diagnosis_test
```

## Complete payload — Assistant, lines 1369–1372

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test ...
```

## Complete payload — Assistant, lines 1383–1387

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
./.venv/bin/pip install -e .
./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test ...
```

## Complete payload — Assistant, lines 1405–1408

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test ...
```

## Complete payload — Assistant, lines 1428–1430

```bash
PYTHONPATH=src python -u src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 1434–1436

```bash
python -u -m aletheia_forensis.dev_diagnosis_test
```

## Complete payload — Assistant, lines 1474–1476

```
/run/media/deck/20 TB/media_library
```

## Complete payload — Assistant, lines 1480–1483

```bash
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test \
    /run/media/deck/20\ TB/media_library
```

## Complete payload — Assistant, lines 1487–1490

```bash
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test \
    "/run/media/deck/20 TB/media_library"
```

## Complete payload — Assistant, lines 1519–1523

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test \
  "/run/media/deck/20_TB/media_library/"
```

## Complete payload — Assistant, lines 1555–1557

```bash
sudo strace -f -s 200 -e trace=openat,read -p "$(pgrep -f aletheia_forensis.dev_diagnosis_test | head -n 1)"
```

## Complete payload — Assistant, lines 1560–1563

```bash
pid="$(pgrep -f aletheia_forensis.dev_diagnosis_test | head -n 1)"
cat /proc/"$pid"/io && echo "----" && ls -l /proc/"$pid"/fd | tail -n 40
```

## Complete payload — Assistant, lines 2360–3262

```python
# src/aletheia_forensis/dev_diagnosis_test.py

from __future__ import annotations

import argparse
import itertools
import json
import os
import shutil
import subprocess
import sys
import time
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


# -------------------------
# Low-overhead console progress
# -------------------------

_SPINNER = itertools.cycle("|/-\\")


def _console(msg: str) -> None:
    # Always flush so Konsole shows it immediately even under buffering weirdness.
    print(msg, flush=True)


class _Progress:
    """
    Single-line progress with spinner and stage.
    Designed to be low overhead and visible in Konsole.
    """

    def __init__(self, *, total: int | None) -> None:
        self.total = total
        self.i = 0
        self.stage = "init"
        self._last_line_len = 0

    def set_stage(self, stage: str) -> None:
        self.stage = stage

    def tick(self, path: Path) -> None:
        self.i += 1
        spin = next(_SPINNER)
        total_s = str(self.total) if self.total is not None else "?"
        line = f"{spin} [{self.i}/{total_s}] {self.stage}: {path}"
        # overwrite line in-place
        pad = max(0, self._last_line_len - len(line))
        sys.stdout.write("\r" + line + (" " * pad))
        sys.stdout.flush()
        self._last_line_len = len(line)

    def note(self, msg: str) -> None:
        # break the spinner line, print a message, then resume
        sys.stdout.write("\n")
        sys.stdout.flush()
        _console(msg)
        self._last_line_len = 0

    def done(self) -> None:
        sys.stdout.write("\n")
        sys.stdout.flush()
        self._last_line_len = 0


# -------------------------
# Media iteration / hashing
# -------------------------

def _iter_media_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _count_media_files(root: Path) -> int:
    n = 0
    for _ in _iter_media_files(root):
        n += 1
    return n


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
        # keep prior behavior (rounded seconds for display); runtime bucketing uses _bucket_seconds(raw, ...)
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
        help="Path to a test folder containing movies, TV episodes, or mixed content.",
    )
    args = parser.parse_args(argv)

    media_root = Path(args.media_root).expanduser().resolve()
    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root must be an existing directory: {media_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    # Count first so we can show [i/total] without storing a giant list of paths.
    _console(f"dev_diagnosis_test: counting media files under: {media_root}")
    t0 = time.time()
    total_files = _count_media_files(media_root)
    if total_files <= 0:
        raise SystemExit(f"No video files found under: {media_root}")
    _console(f"dev_diagnosis_test: count={total_files} (took {time.time() - t0:.2f}s)")

    progress = _Progress(total=total_files)

    # 1) PolicySnapshot (idempotent)
    progress.set_stage("policy_snapshot")
    progress.note("Persisting PolicySnapshot (idempotent)")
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

    # 3) Enumerate files and compute hashes for EvidenceSnapshot input.
    # IMPORTANT: We do NOT store a full list of paths. We only store the (hash,size) list required
    # by persist_evidence_snapshot, and we store paths ONLY for duplicates (for doctor explanation).
    progress.set_stage("hashing_for_snapshot")
    progress.note("Hashing files (for EvidenceSnapshot)")

    files: List[Tuple[str, int]] = []
    # duplicates-only path tracking (memory-safe vs storing all unique paths)
    _first_path_by_hash: Dict[str, str] = {}
    by_hash: Dict[str, List[str]] = {}  # only hashes with >=2 paths will appear here

    # We also need a deterministic second pass later; we just re-walk the tree (no stored paths).
    for p in _iter_media_files(media_root):
        progress.tick(p)

        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))

        ps = str(p)
        if file_hash in by_hash:
            by_hash[file_hash].append(ps)
        else:
            first = _first_path_by_hash.get(file_hash)
            if first is None:
                _first_path_by_hash[file_hash] = ps
            else:
                by_hash[file_hash] = [first, ps]
                # free the single-path entry once it becomes a duplicate
                del _first_path_by_hash[file_hash]

    if not files:
        progress.done()
        raise SystemExit(f"No video files found under: {media_root}")

    progress.done()

    # 4) EvidenceSnapshot
    _console("Persisting EvidenceSnapshot")
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    # 5) EvidenceObjects + ffprobe-derived diagnostics (second walk; no stored paths needed).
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

    progress = _Progress(total=total_files)
    progress.set_stage("evidence_objects")
    progress.note("Persisting EvidenceObjects + ffprobe-derived diagnostics")

    # We must match (file_hash,size) to paths deterministically.
    # We rely on deterministic walk ordering, same as in the hashing pass.
    i = 0
    for p in _iter_media_files(media_root):
        # aligned with files[i]
        if i >= len(files):
            # Should never happen unless filesystem changes mid-run; halt deterministically.
            progress.done()
            raise SystemExit("Filesystem changed during run: more files in pass2 than pass1")

        progress.tick(p)

        file_hash, size = files[i]
        i += 1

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
            progress.set_stage("ffprobe")
            probe = _ffprobe_probe(p)
            progress.set_stage("evidence_objects")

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

    progress.done()

    if i != len(files):
        raise SystemExit("Filesystem changed during run: fewer files in pass2 than pass1")

    # Compute cluster-based episodic members across the whole scan.
    cluster_members = _compute_episodic_cluster_members(duration_by_oid)

    # Build deterministic oid->path mapping for explanation only.
    # (We do NOT keep all paths during pass1. We reconstruct deterministically here.)
    oid_to_path: Dict[str, str] = {}
    progress = _Progress(total=total_files)
    progress.set_stage("oid_to_path")
    progress.note("Building oid->path mapping (deterministic)")
    j = 0
    for p in _iter_media_files(media_root):
        progress.tick(p)
        if j >= len(evidence_object_ids):
            progress.done()
            raise SystemExit("Internal mismatch building oid_to_path")
        oid_to_path[evidence_object_ids[j]] = str(p)
        j += 1
    progress.done()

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

    _console("DEV_DIAGNOSIS_TEST_OK")
    _console(f"media_root: {media_root}")
    _console(f"policy_snapshot_id: {policy_rec.policy_snapshot_id}")
    _console(f"evidence_snapshot_id: {snap['evidence_snapshot_id']}")
    _console(f"toolchain_manifest_id: {_TOOLCHAIN_MANIFEST_ID}")
    _console(f"num_files: {len(files)}")

    _console(f"ffprobe_available: {bool(ffprobe_available)}")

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
        file_hash_to_paths=by_hash,  # duplicates only (memory safe)
        duration_bucket_to_evidence_object_ids=duration_bucket_to_evidence_object_ids,
        duration_bucket_to_paths=duration_bucket_to_paths,
        evidence_object_id_to_file_hash=evidence_object_id_to_file_hash,
        ffprobe_available=ffprobe_available,
        runtime_bucket_seconds=_RUNTIME_BUCKET_SECONDS,
        episodic_candidate_oids=sorted(set(episodic_candidate_oids)),
        episodic_candidate_reasons=dict(episodic_candidate_reasons),
        episodic_candidate_paths=dict(episodic_candidate_paths),
    )

    _console("Running operator (doctor report)")
    report = run_operator(operator_scope=operator_scope, doctor=doctor)
    validate_doctor_report_dict(dict(report))

    report_path = persist_doctor_report(
        evidence_store_root=root_evidence_dir,
        report=report,
    )

    _console(f"doctor_report_id: {report['doctor_report_id']}")
    _console(f"doctor_report_path: {report_path}")
    _console(f"doctor_findings: {len(report['findings'])}")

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

    _console("doctor_findings_verified: " + ",".join(codes))


if __name__ == "__main__":
    main()
```

## Complete payload — Assistant, lines 3268–3270

```
| [153/8421] hashing_for_snapshot: /run/media/deck/20_TB/media_library/Movies/...
```

## Complete payload — Assistant, lines 3281–3284

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/media_library/"
```

## Complete payload — Assistant, lines 3312–4179

```python
# src/aletheia_forensis/dev_diagnosis_test.py

from __future__ import annotations

import argparse
import itertools
import json
import os
import shutil
import subprocess
import sys
import time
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


# -------------------------
# Low-overhead console progress
# -------------------------

_SPINNER = itertools.cycle("|/-\\")


def _console(msg: str) -> None:
    print(msg, flush=True)


def _elide_middle(s: str, max_len: int) -> str:
    if max_len <= 0:
        return ""
    if len(s) <= max_len:
        return s
    if max_len <= 1:
        return "…"
    if max_len <= 10:
        return s[: max_len - 1] + "…"
    head = (max_len - 1) // 2
    tail = max_len - 1 - head
    return s[:head] + "…" + s[-tail:]


class _Progress:
    """
    Single-line progress with spinner and stage.

    Note: without truncation, long paths will *wrap* in Konsole and look like multiple lines.
    We therefore elide long paths to fit terminal width.
    """

    def __init__(self, *, total: int | None) -> None:
        self.total = total
        self.i = 0
        self.stage = "init"

    def set_stage(self, stage: str) -> None:
        self.stage = stage

    def tick(self, path: Path) -> None:
        self.i += 1
        spin = next(_SPINNER)
        total_s = str(self.total) if self.total is not None else "?"

        cols = shutil.get_terminal_size(fallback=(120, 20)).columns
        prefix = f"{spin} [{self.i}/{total_s}] {self.stage}: "
        # Keep at least some room for the path
        path_budget = max(20, cols - len(prefix) - 1)
        path_s = _elide_middle(str(path), path_budget)

        line = prefix + path_s

        # \r = return to line start
        # \x1b[2K = ANSI clear entire line
        sys.stdout.write("\r\x1b[2K" + line)
        sys.stdout.flush()

    def note(self, msg: str) -> None:
        sys.stdout.write("\r\x1b[2K\n")
        sys.stdout.flush()
        _console(msg)

    def done(self) -> None:
        sys.stdout.write("\r\x1b[2K\n")
        sys.stdout.flush()


# -------------------------
# Media iteration / hashing
# -------------------------

def _iter_media_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        filenames.sort()
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() in _VIDEO_EXTS:
                yield p


def _count_media_files(root: Path) -> int:
    n = 0
    for _ in _iter_media_files(root):
        n += 1
    return n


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
    if duration_raw is None:
        return False, None
    if duration_raw < _EPISODIC_WEAK_MIN_SECONDS:
        return False, None
    if duration_raw > _EPISODIC_WEAK_MAX_SECONDS:
        return False, None
    return True, f"duration_weak_window:{duration_raw:.3f}s"


def _compute_episodic_cluster_members(duration_by_oid: Dict[str, float]) -> Dict[str, str]:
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
        help="Path to a test folder containing movies, TV episodes, or mixed content.",
    )
    args = parser.parse_args(argv)

    media_root = Path(args.media_root).expanduser().resolve()
    if not media_root.exists() or not media_root.is_dir():
        raise SystemExit(f"media_root must be an existing directory: {media_root}")

    project_root = Path(__file__).resolve().parents[2]
    root_config_dir = project_root / "config"
    root_evidence_dir = project_root / "evidence_store"

    _console(f"dev_diagnosis_test: counting media files under: {media_root}")
    t0 = time.time()
    total_files = _count_media_files(media_root)
    if total_files <= 0:
        raise SystemExit(f"No video files found under: {media_root}")
    _console(f"dev_diagnosis_test: count={total_files} (took {time.time() - t0:.2f}s)")

    progress = _Progress(total=total_files)

    progress.set_stage("policy")
    progress.note("Persisting PolicySnapshot (idempotent)")
    policy_rec = persist_policy_snapshot(
        root_config_dir=root_config_dir,
        schema_version="PolicySnapshotSchema:1",
        policy_obj={
            "policy_snapshot_version": "1.0",
            "expected_probes": [],
            "notes": f"dev_diagnosis_test: {media_root}",
        },
    )

    extractor_config_bytes = b"dev_diagnosis_test:local_fs:v1"
    extractor = {
        "schema_version": "ExtractorProvenanceSchema:1",
        "extractor_name": "dev_diagnosis_test_local_fs",
        "extractor_binary_hash": "blake3:" + ("0" * 64),
        "extractor_binary_hash_method": "manifest_v1",
        "extractor_config_hash": "blake3:" + blake3_hash(extractor_config_bytes),
    }

    progress.set_stage("hash_snapshot")
    progress.note("Hashing files (for EvidenceSnapshot)")

    files: List[Tuple[str, int]] = []
    _first_path_by_hash: Dict[str, str] = {}
    by_hash: Dict[str, List[str]] = {}

    for p in _iter_media_files(media_root):
        progress.tick(p)
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))

        ps = str(p)
        if file_hash in by_hash:
            by_hash[file_hash].append(ps)
        else:
            first = _first_path_by_hash.get(file_hash)
            if first is None:
                _first_path_by_hash[file_hash] = ps
            else:
                by_hash[file_hash] = [first, ps]
                del _first_path_by_hash[file_hash]

    if not files:
        progress.done()
        raise SystemExit(f"No video files found under: {media_root}")

    progress.done()

    _console("Persisting EvidenceSnapshot")
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    evidence_object_ids: List[str] = []
    file_hash_to_evidence_object_ids: Dict[str, List[str]] = {}
    evidence_object_id_to_file_hash: Dict[str, str] = {}

    duration_bucket_to_evidence_object_ids: Dict[int, List[str]] = {}
    duration_bucket_to_paths: Dict[int, List[str]] = {}

    ffprobe_available = shutil.which("ffprobe") is not None
    ffprobe_durations: List[Tuple[str, float, int]] = []

    duration_by_oid: Dict[str, float] = {}
    per_oid_weak_duration_window: Dict[str, str] = {}
    per_oid_tags_reason: Dict[str, str] = {}
    per_oid_chapters_reason: Dict[str, str] = {}

    episodic_candidate_oids: List[str] = []
    episodic_candidate_reasons: Dict[str, str] = {}
    episodic_candidate_paths: Dict[str, str] = {}

    progress = _Progress(total=total_files)
    progress.set_stage("evidence")
    progress.note("Persisting EvidenceObjects + ffprobe-derived diagnostics")

    i = 0
    for p in _iter_media_files(media_root):
        if i >= len(files):
            progress.done()
            raise SystemExit("Filesystem changed during run: more files in pass2 than pass1")

        progress.tick(p)
        file_hash, size = files[i]
        i += 1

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
            progress.set_stage("ffprobe")
            probe = _ffprobe_probe(p)
            progress.set_stage("evidence")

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

    progress.done()

    if i != len(files):
        raise SystemExit("Filesystem changed during run: fewer files in pass2 than pass1")

    cluster_members = _compute_episodic_cluster_members(duration_by_oid)

    oid_to_path: Dict[str, str] = {}
    progress = _Progress(total=total_files)
    progress.set_stage("map_oid")
    progress.note("Building oid->path mapping (deterministic)")
    j = 0
    for p in _iter_media_files(media_root):
        progress.tick(p)
        if j >= len(evidence_object_ids):
            progress.done()
            raise SystemExit("Internal mismatch building oid_to_path")
        oid_to_path[evidence_object_ids[j]] = str(p)
        j += 1
    progress.done()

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

    for oid in all_oids_sorted:
        if oid in episodic_candidate_reasons:
            continue
        if oid in per_oid_weak_duration_window:
            episodic_candidate_oids.append(oid)
            episodic_candidate_reasons[oid] = per_oid_weak_duration_window[oid]
            episodic_candidate_paths[oid] = oid_to_path.get(oid, "unknown_path")

    _console("DEV_DIAGNOSIS_TEST_OK")
    _console(f"media_root: {media_root}")
    _console(f"policy_snapshot_id: {policy_rec.policy_snapshot_id}")
    _console(f"evidence_snapshot_id: {snap['evidence_snapshot_id']}")
    _console(f"toolchain_manifest_id: {_TOOLCHAIN_MANIFEST_ID}")
    _console(f"num_files: {len(files)}")
    _console(f"ffprobe_available: {bool(ffprobe_available)}")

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

    _console("Running operator (doctor report)")
    report = run_operator(operator_scope=operator_scope, doctor=doctor)
    validate_doctor_report_dict(dict(report))

    report_path = persist_doctor_report(
        evidence_store_root=root_evidence_dir,
        report=report,
    )

    _console(f"doctor_report_id: {report['doctor_report_id']}")
    _console(f"doctor_report_path: {report_path}")
    _console(f"doctor_findings: {len(report['findings'])}")

    loaded = json.loads(report_path.read_text(encoding="utf-8"))
    validate_doctor_report_dict(loaded)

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

    _console("doctor_findings_verified: " + ",".join(codes))


if __name__ == "__main__":
    main()
```

## Complete payload — Assistant, lines 4206–4214

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

ROOT="/run/media/deck/20_TB/media_library"
OUT="work/media_library_tree_L4_$(date -u +%Y%m%dT%H%M%SZ).txt"

tree -a -L 4 "$ROOT" > "$OUT"
echo "WROTE: $OUT"
```

## Complete payload — Assistant, lines 4218–4233

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

ROOT="/run/media/deck/20_TB/media_library"
OUT="work/media_library_movies_tv_L4_$(date -u +%Y%m%dT%H%M%SZ).txt"

{
  echo "=== MOVIES ==="
  tree -a -L 4 "$ROOT/movies" 2>/dev/null || echo "(no $ROOT/movies)"
  echo
  echo "=== TV_SHOWS ==="
  tree -a -L 4 "$ROOT/tv_shows" 2>/dev/null || echo "(no $ROOT/tv_shows)"
} > "$OUT"

echo "WROTE: $OUT"
```

## Complete payload — Assistant, lines 4241–4250

```bash
ROOT="/run/media/deck/20_TB/media_library"

if [ -d "$ROOT/movies" ]; then
  echo "MOVIE_TITLE_DIRS:"
  find "$ROOT/movies" -mindepth 1 -maxdepth 1 -type d -printf '.' | wc -c
else
  echo "No movies dir at: $ROOT/movies"
fi
```

## Complete payload — Assistant, lines 4254–4263

```bash
ROOT="/run/media/deck/20_TB/media_library"

if [ -d "$ROOT/tv_shows" ]; then
  echo "TV_SHOW_DIRS:"
  find "$ROOT/tv_shows" -mindepth 1 -maxdepth 1 -type d -printf '.' | wc -c
else
  echo "No tv_shows dir at: $ROOT/tv_shows"
fi
```

## Complete payload — Assistant, lines 4267–4278

```bash
ROOT="/run/media/deck/20_TB/media_library"

m=0
t=0
[ -d "$ROOT/movies" ] && m=$(find "$ROOT/movies" -mindepth 1 -maxdepth 1 -type d -printf '.' | wc -c)
[ -d "$ROOT/tv_shows" ] && t=$(find "$ROOT/tv_shows" -mindepth 1 -maxdepth 1 -type d -printf '.' | wc -c)

echo "EST_DISTINCT_TITLES_APPROX (movies + tv_shows): $((m+t))"
echo "  movies=$m"
echo "  tv_shows=$t"
```

## Complete payload — Assistant, lines 4288–4322

```bash
cd /home/deck/ai-computer-diagnostician/aletheia-forensis

ROOT="/run/media/deck/20_TB/media_library"
OUT="work/duplicate_title_dirs_$(date -u +%Y%m%dT%H%M%SZ).txt"

{
  echo "=== MOVIES duplicate dirnames (exact matches) ==="
  if [ -d "$ROOT/movies" ]; then
    find "$ROOT/movies" -mindepth 1 -maxdepth 1 -type d -printf '%f\t%p\n' \
      | sort -k1,1 \
      | awk -F'\t' '
          {name=$1; path=$2; count[name]++; paths[name]=paths[name] "\n  - " path}
          END {for (n in count) if (count[n]>1) print n " (" count[n] "):" paths[n] "\n"}
        '
  else
    echo "(no $ROOT/movies)"
  fi

  echo
  echo "=== TV_SHOWS duplicate dirnames (exact matches) ==="
  if [ -d "$ROOT/tv_shows" ]; then
    find "$ROOT/tv_shows" -mindepth 1 -maxdepth 1 -type d -printf '%f\t%p\n' \
      | sort -k1,1 \
      | awk -F'\t' '
          {name=$1; path=$2; count[name]++; paths[name]=paths[name] "\n  - " path}
          END {for (n in count) if (count[n]>1) print n " (" count[n] "):" paths[n] "\n"}
        '
  else
    echo "(no $ROOT/tv_shows)"
  fi
} > "$OUT"

echo "WROTE: $OUT"
```

## Complete payload — Assistant, lines 4338–4340

```bash
/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_title_dirs_*.txt
```

## Complete payload — Assistant, lines 4344–4346

```bash
ls -lh /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_title_dirs_*.txt
```

## Complete payload — Assistant, lines 4350–4352

```bash
less /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_title_dirs_*.txt
```

## Complete payload — Assistant, lines 4358–4360

```
/mnt/data/media_library_tree_L4_20260212T033658Z.txt
```

## Complete payload — Assistant, lines 4366–4368

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/work/media_library_tree_L4_20260212T033658Z.txt
```

## Complete payload — Assistant, lines 4389–4391

```
/run/media/deck/20_TB/media_library/movies
```

## Unmatched fragment — Assistant, lines 4451–4455

```bash
ROOT="/run/media/deck/20_TB/media_library/movies"

find "$ROOT" -mindepth 1 -maxdepth


## Complete payload — Assistant, lines 4584–4586

```bash
du -sh /run/media/deck/20_TB/media_library/movies
```

## Complete payload — Assistant, lines 4596–4598

```
duplicate_ratio ≈ 2825 / 5300 ≈ 53%
```

## Complete payload — Assistant, lines 4602–4604

```
14T
```

## Complete payload — Assistant, lines 4608–4610

```
14T × 0.53 ≈ 7.4T potentially duplicate space
```

## Complete payload — Assistant, lines 4622–4626

```bash
cd /run/media/deck/20_TB/media_library/movies

du -s --block-size=1 * > /home/deck/ai-computer-diagnostician/aletheia-forensis/work/movie_folder_sizes_bytes.txt
```

## Complete payload — Assistant, lines 4689–4691

```
7.8 TB × 0.53 ≈ 4.1 TB
```

## Complete payload — Assistant, lines 4727–4729

```bash
du -s --block-size=1 *
```

## Complete payload — Assistant, lines 4915–4975

```bash
python3 - << 'PY'
from pathlib import Path
import re
from collections import defaultdict

sizes_path = Path("/mnt/data/movie_folder_sizes_bytes.txt")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_movie_groups_sorted_by_waste.txt")

lines = sizes_path.read_text(encoding="utf-8", errors="ignore").splitlines()

entries = []
for line in lines:
    parts = line.split(maxsplit=1)
    if len(parts) != 2:
        continue
    size = int(parts[0])
    name = parts[1].strip()
    entries.append((name, size))

def normalize_folder(name: str) -> str:
    s = name.strip()
    s = re.sub(r"\s*\(\d+\)$", "", s)  # remove (1),(2)...
    s = re.sub(r"\s*-\s*Copy$", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s*copy\s*\(\d+\)$", "", s, flags=re.IGNORECASE)
    s = re.sub(r'_[A-Z0-9\-]+$', '', s)  # remove rating suffix
    s = s.replace("_", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

groups = defaultdict(list)

for name, size in entries:
    key = normalize_folder(name)
    groups[key].append((name, size))

report = []

for key, items in groups.items():
    if len(items) <= 1:
        continue
    items_sorted = sorted(items, key=lambda x: x[1], reverse=True)
    total = sum(size for _, size in items_sorted)
    keep = items_sorted[0][1]
    waste = total - keep
    report.append((waste, key, items_sorted))

report.sort(reverse=True, key=lambda x: x[0])

def gb(b): return b / (1024**3)

with out_path.open("w", encoding="utf-8") as f:
    for waste, key, items in report:
        f.write(f"{key} :: reclaimable {gb(waste):.2f} GB\n")
        for name, size in items:
            f.write(f"   - {name} :: {gb(size):.2f} GB\n")
        f.write("\n")

print("WROTE:", out_path)
PY
```

## Unmatched fragment — User, lines 5042–5051

           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_abc.py", line 632, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/mnt/data/movie_folder_sizes_bytes.txt'
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 5060–5062

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/work/movie_folder_sizes_bytes.txt
```

## Complete payload — Assistant, lines 5066–5125

```bash
python3 - << 'PY'
from pathlib import Path
import re
from collections import defaultdict

sizes_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/movie_folder_sizes_bytes.txt")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_movie_groups_sorted_by_waste.txt")

lines = sizes_path.read_text(encoding="utf-8", errors="ignore").splitlines()

entries = []
for line in lines:
    parts = line.split(maxsplit=1)
    if len(parts) != 2:
        continue
    size = int(parts[0])
    name = parts[1].strip()
    entries.append((name, size))

def normalize_folder(name: str) -> str:
    s = name.strip()
    s = re.sub(r"\s*\(\d+\)$", "", s)  # remove (1),(2)...
    s = re.sub(r"\s*-\s*Copy$", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s*copy\s*\(\d+\)$", "", s, flags=re.IGNORECASE)
    s = re.sub(r'_[A-Z0-9\-]+$', '', s)  # remove rating suffix
    s = s.replace("_", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

groups = defaultdict(list)

for name, size in entries:
    key = normalize_folder(name)
    groups[key].append((name, size))

report = []
for key, items in groups.items():
    if len(items) <= 1:
        continue
    items_sorted = sorted(items, key=lambda x: x[1], reverse=True)
    total = sum(size for _, size in items_sorted)
    keep = items_sorted[0][1]
    waste = total - keep
    report.append((waste, key, items_sorted))

report.sort(reverse=True, key=lambda x: x[0])

def gb(b): return b / (1024**3)

with out_path.open("w", encoding="utf-8") as f:
    for waste, key, items in report:
        f.write(f"{key} :: reclaimable {gb(waste):.2f} GB\n")
        for name, size in items:
            f.write(f"   - {name} :: {gb(size):.2f} GB\n")
        f.write("\n")

print("WROTE:", out_path)
PY
```

## Complete payload — Assistant, lines 5129–5131

```bash
less /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_movie_groups_sorted_by_waste.txt
```

## Complete payload — Assistant, lines 5135–5137

```bash
sed -n '1,250p' /home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_movie_groups_sorted_by_waste.txt
```

## Complete payload — Assistant, lines 5178–5180

```bash
iostat -dx 2
```

## Complete payload — Assistant, lines 5202–5204

```bash
lsblk
```

## Complete payload — Assistant, lines 5208–5212

```
sda
sdb
nvme0n1
```

## Complete payload — Assistant, lines 5218–5220

```bash
watch -n 2 cat /proc/diskstats | grep sda
```

## Complete payload — Assistant, lines 5237–5240

```
7.8 TB ≈ 8,000,000 MB
8,000,000 MB / 150 MB/s ≈ 53,333 seconds ≈ 14.8 hours
```

## Complete payload — Assistant, lines 5267–5269

```bash
ls -lh /run/media/deck/20_TB/media_library/movies
```

## Complete payload — Assistant, lines 5275–5277

```bash
watch -n 5 'grep hash_snapshot /proc/$(pgrep -f dev_diagnosis_test)/fdinfo/* 2>/dev/null'
```

## Complete payload — Assistant, lines 5283–5285

```
[587/5870]
```

## Complete payload — Assistant, lines 5365–5369

```
7.8 TB ≈ 8,000,000 MB
8,000,000 / 150 ≈ 53,333 seconds
≈ 14.8 hours
```

## Complete payload — Assistant, lines 5412–5414

```
[587/5870]
```

## Unmatched fragment — User, lines 5509–5515

    ~~~~^^
  File "/home/deck/ai-computer-diagnostician/aletheia-forensis/src/aletheia_forensis/dev_diagnosis_test.py", line 860, in main
    assert codes == sorted(expected), (codes, expected)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: (['DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'DUPLICATE_CONTENT', 'POSSIBLE_EPISODIC_CONTENT', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_SAME_RUNTIME'], ['DUPLICATE_CONTENT', 'POSSIBLE_SAME_RUNTIME', 'POSSIBLE_EPISODIC_CONTENT'])
(1)(deck@steamdeck aletheia-forensis)$


## Complete payload — Assistant, lines 5525–5527

```py
codes = sorted(f["finding_code"] for f in loaded["findings"])
```

## Complete payload — Assistant, lines 5543–6346

```python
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

    print("dev_diagnosis_test: counting media files under:", str(media_root))
    import time
    t0 = time.time()
    count = sum(1 for _ in _iter_media_files(media_root))
    dt = time.time() - t0
    print(f"dev_diagnosis_test: count={count} (took {dt:.2f}s)")
    print()
    print("Persisting PolicySnapshot (idempotent)")
    print()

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

    print("Hashing files (for EvidenceSnapshot)")
    print()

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

    total = count
    i = 0
    for p in _iter_media_files(media_root):
        i += 1
        if i % 50 == 0 or i == 1:
            print(f"- [{i}/{total}] hash_snapshot: {p}")
        file_hash = _blake3_file_streaming(p)
        size = p.stat().st_size
        files.append((file_hash, size))
        paths.append(p)
        by_hash.setdefault(file_hash, []).append(str(p))

    if not files:
        raise SystemExit(f"No video files found under: {media_root}")

    print()
    print("Persisting EvidenceSnapshot")
    print()

    # 4) EvidenceSnapshot
    snap = persist_evidence_snapshot(
        root_evidence_dir=root_evidence_dir,
        policy_snapshot_id=policy_rec.policy_snapshot_id,
        extractors=[extractor],
        files=files,
    )

    print("Persisting EvidenceObjects + ffprobe-derived diagnostics")
    print()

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

    print()
    print("Building oid->path mapping (deterministic)")
    print()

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

    print("Running operator (doctor report)")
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

    # NOTE: For real libraries there can be many findings with the same finding_code.
    # This dev check only asserts that the *set* of codes matches expectation.
    codes_unique = sorted({f["finding_code"] for f in loaded["findings"]})
    expected_unique = sorted(set(expected))
    assert codes_unique == expected_unique, (codes_unique, expected_unique)

    print("doctor_findings_verified:", ",".join(codes_unique))


if __name__ == "__main__":
    main()
```

## Complete payload — Assistant, lines 6354–6356

```bash
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/media_library/"
```

## Complete payload — Assistant, lines 6397–6443

```bash
python3 - <<'PY'
from __future__ import annotations

import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups.txt")

report = json.loads(report_path.read_text(encoding="utf-8"))

dupes = [f for f in report.get("findings", []) if f.get("finding_code") == "DUPLICATE_CONTENT"]

def extract_file_hash_and_paths(expl: str) -> tuple[str | None, list[str]]:
    # explanation format in dev_diagnosis_test:
    # "Same file_hash detected at multiple paths.\nfile_hash: <hash>\npaths:\n - <p1>\n - <p2>..."
    h = None
    paths: list[str] = []
    for line in expl.splitlines():
        line = line.rstrip("\n")
        if line.startswith("file_hash:"):
            h = line.split("file_hash:", 1)[1].strip()
        elif line.startswith(" - "):
            paths.append(line[3:])
    return h, paths

lines: list[str] = []
for f in dupes:
    expl = f.get("explanation", "")
    if not isinstance(expl, str):
        continue
    h, paths = extract_file_hash_and_paths(expl)
    if not h or len(paths) < 2:
        continue
    lines.append(f"{h} :: {len(paths)} paths")
    for p in sorted(paths):
        lines.append(f"  - {p}")
    lines.append("")

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text("\n".join(lines), encoding="utf-8")

print("WROTE:", out_path)
print("DUP_GROUPS:", len(dupes))
PY
```

## Complete payload — Assistant, lines 6532–6661

```bash
python3 - <<'PY'
from __future__ import annotations

from pathlib import Path
import os
import stat

in_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups.txt")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/duplicate_filehash_groups_reclaimable_sorted.txt")

text = in_path.read_text(encoding="utf-8", errors="ignore").splitlines()

groups: list[tuple[str, list[Path]]] = []
cur_hash: str | None = None
cur_paths: list[Path] = []

def flush():
    global cur_hash, cur_paths
    if cur_hash and len(cur_paths) >= 2:
        groups.append((cur_hash, cur_paths))
    cur_hash = None
    cur_paths = []

for line in text:
    line = line.rstrip("\n")
    if not line.strip():
        flush()
        continue
    if line.startswith("blake3:") and "::" in line:
        flush()
        cur_hash = line.split("::", 1)[0].strip()
        continue
    if line.startswith("  - "):
        cur_paths.append(Path(line[4:]))

flush()

def file_sig(p: Path) -> tuple[int, int] | None:
    try:
        st = p.stat()
    except FileNotFoundError:
        return None
    # (device,inode) helps detect hardlinks (same physical file)
    return (st.st_dev, st.st_ino)

report: list[tuple[int, int, str, list[tuple[int, str, str]]]] = []
# (waste_bytes, total_bytes, hash, entries[(size, path, note)])

missing_paths = 0
hardlink_savings_note = 0

for h, paths in groups:
    entries: list[tuple[int, str, str]] = []
    seen_inodes: set[tuple[int, int]] = set()

    for p in paths:
        try:
            st = p.stat()
        except FileNotFoundError:
            missing_paths += 1
            entries.append((0, str(p), "MISSING"))
            continue

        sz = int(st.st_size)
        sig = (st.st_dev, st.st_ino)

        if sig in seen_inodes:
            # Same inode appears multiple times => hardlink or same file via different paths.
            # Deleting one name might NOT reclaim space. Mark it.
            hardlink_savings_note += 1
            entries.append((sz, str(p), "SAME_INODE_AS_ANOTHER_PATH"))
        else:
            seen_inodes.add(sig)
            entries.append((sz, str(p), ""))

    # Sort descending by size; "keep" = largest byte-count (ties arbitrary but deterministic by path)
    entries_sorted = sorted(entries, key=lambda x: (-x[0], x[1]))

    # Conservative reclaimable:
    # - If there are SAME_INODE paths, treat them as 0 reclaimable (already same bytes).
    # - Waste is sum of sizes for entries that are NOT the chosen keep AND not SAME_INODE and not MISSING.
    keep_size = entries_sorted[0][0] if entries_sorted else 0
    waste = 0
    total = 0

    for i, (sz, pstr, note) in enumerate(entries_sorted):
        total += sz
        if i == 0:
            continue
        if note in ("MISSING", "SAME_INODE_AS_ANOTHER_PATH"):
            continue
        waste += sz

    report.append((waste, total, h, entries_sorted))

report.sort(key=lambda x: x[0], reverse=True)

def gib(b: int) -> float:
    return b / (1024**3)

total_waste = sum(w for w, _, _, _ in report)
total_dupe_bytes = sum(t for _, t, _, _ in report)

lines: list[str] = []
lines.append(f"GROUPS: {len(report)}")
lines.append(f"TOTAL_DUP_BYTES (includes kept copies): {gib(total_dupe_bytes):.2f} GiB")
lines.append(f"CONSERVATIVE_RECLAIMABLE_BYTES: {gib(total_waste):.2f} GiB")
lines.append(f"MISSING_PATHS: {missing_paths}")
lines.append(f"PATHS_MARKED_SAME_INODE: {hardlink_savings_note}")
lines.append("")
lines.append("Top groups by reclaimable space (conservative):")
lines.append("")

for waste, total, h, entries in report:
    if waste <= 0:
        continue
    lines.append(f"{h} :: reclaimable {gib(waste):.2f} GiB (group total {gib(total):.2f} GiB)")
    for i, (sz, pstr, note) in enumerate(entries):
        tag = "KEEP" if i == 0 else "DUPE"
        extra = f" [{note}]" if note else ""
        lines.append(f"  - {tag} {gib(sz):.2f} GiB :: {pstr}{extra}")
    lines.append("")

out_path.write_text("\n".join(lines), encoding="utf-8")
print("WROTE:", out_path)
print("GROUPS:", len(report))
print("CONSERVATIVE_RECLAIMABLE_GiB:", f"{gib(total_waste):.2f}")
PY
```

## Complete payload — Assistant, lines 6710–6713

```python
codes = sorted(f["finding_code"] for f in loaded["findings"])
assert codes == sorted(expected), (codes, expected)
```

## Complete payload — Assistant, lines 6717–6720

```python
codes = sorted(set(f["finding_code"] for f in loaded["findings"]))
assert codes == sorted(expected), (codes, expected)
```

## Complete payload — Assistant, lines 6983–6985

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test ...
```

## Complete payload — Assistant, lines 7341–7344

```python
codes = sorted(f["finding_code"] for f in loaded["findings"])
assert codes == sorted(expected), (codes, expected)
```

## Complete payload — Assistant, lines 7744–7746

```bash
PYTHONPATH=src ./.venv/bin/python -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/media_library/"
```

## Complete payload — Assistant, lines 7759–7764

```
DEV_DIAGNOSIS_TEST_COMPLETE
stop_state: RESOLVED
duplicate_groups: 523
conservative_reclaimable_GiB: 2255.82
```

## Complete payload — Assistant, lines 7835–7837

```
src/aletheia_forensis/dev_diagnosis_test.py
```

## Complete payload — Assistant, lines 7841–7846

```python
codes = sorted(f["finding_code"] for f in loaded["findings"])
assert codes == sorted(expected), (codes, expected)

print("doctor_findings_verified:", ",".join(codes))
```

## Complete payload — Assistant, lines 7850–7865

```python
codes = sorted(set(f["finding_code"] for f in loaded["findings"]))

summary = {
    "finding_categories": codes,
    "duplicate_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "DUPLICATE_CONTENT"),
    "runtime_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_SAME_RUNTIME"),
    "episodic_flags": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_EPISODIC_CONTENT"),
}

print("DEV_DIAGNOSIS_TEST_COMPLETE")
print("finding_categories:", ",".join(codes))
print("duplicate_groups:", summary["duplicate_groups"])
print("runtime_groups:", summary["runtime_groups"])
print("episodic_flags:", summary["episodic_flags"])
```

## Complete payload — Assistant, lines 7927–7929

```bash
PYTHONPATH=src ./.venv/bin/python -u -m aletheia_forensis.dev_diagnosis_test "/run/media/deck/20_TB/media_library/"
```

## Complete payload — Assistant, lines 8020–8022

```
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

## Complete payload — Assistant, lines 8063–8100

```bash
python3 - <<'PY'
from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

# Existing doctor report (no re-scan)
report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")

out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/dev_diagnosis_summary.json")

report = json.loads(report_path.read_text(encoding="utf-8"))

findings = report.get("findings", [])

codes = [f.get("finding_code") for f in findings if isinstance(f.get("finding_code"), str)]
counter = Counter(codes)

summary = {
    "schema": "dev_diagnosis_summary_v1",
    "doctor_report_id": report.get("doctor_report_id"),
    "evidence_snapshot_id": report.get("evidence_snapshot_id"),
    "policy_snapshot_id": report.get("policy_snapshot_id"),
    "total_findings": len(findings),
    "finding_categories": sorted(set(codes)),
    "counts_by_category": dict(sorted(counter.items())),
}

out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

print("WROTE:", out_path)
print("TOTAL_FINDINGS:", summary["total_findings"])
print("COUNTS_BY_CATEGORY:", summary["counts_by_category"])
PY
```

## Complete payload — Assistant, lines 8183–8211

```bash
python3 - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
report = json.loads(report_path.read_text(encoding="utf-8"))

epis = [f for f in report.get("findings", []) if f.get("finding_code") == "POSSIBLE_EPISODIC_CONTENT"]
print("EPISODIC_FINDINGS:", len(epis))
if not epis:
    raise SystemExit(0)

f0 = epis[0]
refs = f0.get("authoritative_refs", [])
print("EPISODIC_REF_COUNT:", len(refs))

# Show first 25 refs
for oid in refs[:25]:
    print(" -", oid)

# Optional: quick sanity — does the explanation contain many lines?
expl = f0.get("explanation", "")
if isinstance(expl, str):
    lines = expl.splitlines()
    print("EXPLANATION_LINES:", len(lines))
PY
```

## Complete payload — Assistant, lines 8277–8280

```py
codes = sorted(f["finding_code"] for f in loaded["findings"])
assert codes == sorted(expected)
```

## Complete payload — Assistant, lines 8290–8292

```py
codes = sorted(set(f["finding_code"] for f in loaded["findings"]))
```

## Complete payload — Assistant, lines 8305–8336

```bash
python3 - <<'PY'
from __future__ import annotations
import json
from pathlib import Path

report_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json")
out_path = Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/work/episodic_candidates_paths.txt")

report = json.loads(report_path.read_text(encoding="utf-8"))
epis = [f for f in report.get("findings", []) if f.get("finding_code") == "POSSIBLE_EPISODIC_CONTENT"]
if not epis:
    out_path.write_text("", encoding="utf-8")
    print("WROTE:", out_path, "(no episodic finding)")
    raise SystemExit(0)

expl = epis[0].get("explanation", "")
paths = []
if isinstance(expl, str):
    for line in expl.splitlines():
        # explanation lines look like: " - <oid> | <reason> | <path>"
        if line.startswith(" - ") and " | " in line:
            parts = line[3:].split(" | ")
            if len(parts) == 3:
                paths.append(parts[2])

paths = sorted(set(paths))
out_path.write_text("\n".join(paths) + "\n", encoding="utf-8")
print("WROTE:", out_path)
print("EPISODIC_PATHS:", len(paths))
PY
```

## Complete payload — Assistant, lines 8373–8404

```py
    if not expected:
        expected.append("NO_ISSUES_DETECTED")

    # Compare categories, not raw repeated codes.
    codes = sorted(set(f["finding_code"] for f in loaded["findings"]))

    assert codes == sorted(expected), (codes, expected)

    # Human-usable summary
    summary = {
        "finding_categories": codes,
        "duplicate_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "DUPLICATE_CONTENT"),
        "runtime_groups": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_SAME_RUNTIME"),
        "episodic_findings": sum(1 for f in loaded["findings"] if f["finding_code"] == "POSSIBLE_EPISODIC_CONTENT"),
    }

    # If episodic is present, it’s one aggregate finding; count refs separately.
    episodic_ref_count = 0
    for f in loaded["findings"]:
        if f.get("finding_code") == "POSSIBLE_EPISODIC_CONTENT":
            refs = f.get("authoritative_refs", [])
            if isinstance(refs, list):
                episodic_ref_count += len(refs)

    print("DEV_DIAGNOSIS_TEST_COMPLETE")
    print("finding_categories:", ",".join(codes))
    print("duplicate_groups:", summary["duplicate_groups"])
    print("runtime_groups:", summary["runtime_groups"])
    print("episodic_findings:", summary["episodic_findings"])
    print("episodic_ref_count:", episodic_ref_count)
```

## Complete payload — Assistant, lines 8877–8879

```
/home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Complete payload — Assistant, lines 8883–8885

```
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis
```

## Complete payload — Assistant, lines 8901–8903

```
tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis > /home/deck/ai-computer-diagnostician/aletheia-forensis/work/repository_tree_L5.txt
```

## Complete payload — Assistant, lines 8907–8909

```
/home/deck/ai-computer-diagnostician/aletheia-forensis/work/repository_tree_L5.txt
```

## Complete payload — Assistant, lines 8977–8979

```
/run/media/deck/20_TB/media_library
```

## Complete payload — Assistant, lines 8997–8999

```
evidence_store/operator_reports/dr_c936850a145348f5a677b3a350aaafb5d6907546e94787d0d9de9c1a51e42a5e.json
```

## Complete payload — Assistant, lines 9002–9007

```
work/duplicate_filehash_groups.txt
work/duplicate_filehash_groups_reclaimable_sorted.txt
work/episodic_candidates_paths.txt
work/dev_diagnosis_summary.json
```

## Complete payload — Assistant, lines 9104–9106

```
.
```