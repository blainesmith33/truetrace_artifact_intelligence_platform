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
