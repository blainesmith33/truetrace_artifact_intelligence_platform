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
