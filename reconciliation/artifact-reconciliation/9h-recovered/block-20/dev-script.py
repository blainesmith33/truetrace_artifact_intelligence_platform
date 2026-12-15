from __future__ import annotations

import json
from pathlib import Path

paths = [
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:197c622e49d2436ba1b08fffcaeec9ec9080534d2fa0e9282de2d15c6ea2d69b.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:c045efcd7972b0362671d0dd3a59becefdd3a0b9e9278511b56141ad144cfe1f.json"),
    Path("/home/deck/ai-computer-diagnostician/aletheia-forensis/evidence_store/objects/blake3/blake3:41a59bbdf43cd77f8a21fab1708f9852fd0811bf0f390a242eea119a774fa549.json"),
]

def pick(d: dict, *keys: str):
    for k in keys:
        if k in d:
            return d[k]
    return None

for p in paths:
    d = json.loads(p.read_text(encoding="utf-8"))
    qid = pick(d, "quality_object_id", "id")
    evid = pick(d, "evidence_object_id")
    esid = pick(d, "evidence_snapshot_id")
    psid = pick(d, "policy_snapshot_id")
    pq = pick(d, "pq", "playback_quality")
    ec = pick(d, "ec", "evidence_completeness")
    penalties = pick(d, "penalties_applied", "ec_penalties_applied")
    signals = pick(d, "signals")

    print("----")
    print("path:", p)
    print("quality_object_id:", qid)
    print("evidence_object_id:", evid)
    print("evidence_snapshot_id:", esid)
    print("policy_snapshot_id:", psid)
    print("pq:", pq)
    print("ec:", ec)
    print("penalties_applied_type:", type(penalties).__name__)
    if isinstance(penalties, list):
        print("penalties_applied_len:", len(penalties))
    if signals is not None:
        print("signals_type:", type(signals).__name__)
