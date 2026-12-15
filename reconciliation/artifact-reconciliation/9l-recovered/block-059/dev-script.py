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

dups = [h for h, c in Counter(file_hashes).items() if c > 1]

print("EVIDENCE OBJECT AUDIT")
print("  matched_evidence_objects:", len(objs))
print("  have_file_hash:", has_file_hash)
print("  have_any_video_stream_hash_candidate:", has_any_v, "candidates=", v_keys)
print("  have_any_audio_stream_hash_candidate:", has_any_a, "candidates=", a_keys)
print("  have_both_video_and_audio_candidates (Tier2 eligible):", has_both_va)
print("  tier1_duplicate_file_hashes_found:", len(dups))
if dups:
    print("  sample_duplicate_file_hashes:", dups[:10])

# Show the most common keys so we can spot the real stream hash field names.
print("\nTOP KEYS PRESENT IN EVIDENCEOBJECTS (top 40):")
for k, c in present_keys.most_common(40):
    print(f"  {k}: {c}")

