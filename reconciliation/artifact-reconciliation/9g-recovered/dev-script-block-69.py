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
    # show concise summaries so we can see what the new structure is
    print("interesting_summaries:")
    for k, v in s["interesting_summaries"].items():
        print(" -", k, "=>", v)
