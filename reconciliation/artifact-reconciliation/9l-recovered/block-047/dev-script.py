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
