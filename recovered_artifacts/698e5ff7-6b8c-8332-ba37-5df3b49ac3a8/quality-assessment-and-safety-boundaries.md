# Quality assessment question, user duplicate patterns and historical unsafe suggestions

Historical source recovery, 2026-12-15. Raw: `TrueTrace/9p. AI Operator _ Library Doctor_698e5ff7-6b8c-8332-ba37-5df3b49ac3a8.raw.json` (blob `6f1505932ff9bb5d91cad36396edcb12f3d2840e`); Markdown blob `78e81b3cf500d153f509ce1a380f464b56314448`. Historical evidence only, not new authorization or runtime certification.

## Source user message `1e7dc86a-891c-4bfe-b35d-a57d762d30ea`

I have a question. did this last full scan at least tell the difference in quality of the duplicates? is there a way to safely delete all the duplicates now, rather than waiting for this to do it? I can always create duplicates later for testing.

---

## Source assistant message `7098f8f3-9df6-42b3-aacb-293dbbf8ba67`

Short answer: **only if the duplicates are byte-identical.**  
If they differ in quality (bitrate, resolution, encode, cut), you must not bulk-delete based on this report alone.

Let’s separate the cases cleanly.

---

# 1️⃣ Did the scan detect quality differences?

Your report shows large `POSSIBLE_*` clusters (runtime + episodic).  
Those are **heuristic similarity signals**, not byte identity.

They do **not** mean:
- Same file
- Same encode
- Same resolution
- Same bitrate

They only mean:
- Similar duration
- Structural resemblance
- Possibly episodic pattern

So:  
⚠️ You **cannot** safely delete based on that cluster.

---

# 2️⃣ When is it safe to auto-delete?

Only when:

```
file_hash (blake3 of raw bytes) is identical
```

If two files have the same `blake3:<digest>`:
- They are bit-for-bit identical
- Quality is identical
- Safe to keep one copy

Anything else is *not* safe.

---

# 3️⃣ Check whether you actually have byte-identical duplicates

Run this (safe inspection only):

```bash
jq -r '.findings[].authoritative_refs[]?' "$FILE" \
  | sort \
  | uniq -c \
  | awk '$1>1'
```

You already ran something like this — it showed counts of 2 or 3.

That means:

Those specific `blake3:` IDs appear multiple times inside findings.

But that does **not** mean duplicate files.  
It just means they’re referenced in multiple findings.

We need to check actual file-level duplication.

---

# 4️⃣ Safe duplicate detection (filesystem level)

This checks for multiple physical paths with the same content hash.

```bash
find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort \
| awk '{print $1}' \
| uniq -c \
| awk '$1>1'
```

If this prints nothing → you have no true byte duplicates.

If it prints hashes → those are safe dedupe candidates.

---

# 5️⃣ If duplicates exist, how to safely delete

First, list paths per hash:

```bash
find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort > all_hashes.txt

awk '{print $1}' all_hashes.txt | uniq -d > dup_hashes.txt

grep -Ff dup_hashes.txt all_hashes.txt
```

That prints every file grouped by identical content hash.

Then you manually:
- Keep one per hash
- Delete the rest

This is 100% safe dedupe.

---

# 6️⃣ What you should NOT do

Do NOT:
- Delete everything inside that episodic cluster
- Delete based on runtime similarity
- Delete based on folder grouping
- Delete based on heuristic warnings

Those clusters are similarity buckets — not identity buckets.

---

# 7️⃣ Direct Answer to Your Question

> did this last full scan tell the difference in quality of duplicates?

Not deterministically.  
It flagged similarity, not quality ranking.

> can I safely delete all duplicates now?

Only if duplicates share identical `blake3` file hashes.

Anything else risks deleting higher-quality encodes.

---

If you want, I can give you **one single command** that lists only truly safe-to-delete files (bit-identical copies) and nothing else.

---

## Source user message `22f67968-b020-4091-8f09-6e50cb413a09`

(deck@steamdeck aletheia-forensis)$ find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort \
| awk '{print $1}' \
| uniq -d \
| wc -l
find: ‘/run/media/deck/20_TB/media_library’: No such file or directory
xargs: blake3: No such file or directory
0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `ef64d85d-f610-4de8-8f70-6ebd022cef02`

(deck@steamdeck aletheia-forensis)$ find /run/media/deck/20_TB/media_library -type f -print0 \
| xargs -0 -n1 blake3 \
| sort \
| awk '{print $1}' \
| uniq -d \
| wc -l
xargs: blake3: No such file or directory
0
(deck@steamdeck aletheia-forensis)$ 

---

## Source user message `8856f657-1c01-4fa2-9149-f55127ed5a76`

/run/media/deck/20_TB/

I renamed it

---

## Source user message `1a930e3a-971b-4ea6-bdb3-0513bf122739`

there has to be another way to get rid of the bulk duplicates, when the files were put on the drive they either ended with a (1), (2), or (3). I also saw that in some cases the duplicates were renamed in the year, so if the movie was (2008), then it would rename the dupes (2009),(2010), and (2011). those were the only two I noticed, can we scan the drive for all folders with these "extra" fields and delete those?

---

## Source assistant message `0d327595-09af-4491-a356-cdc668af2349`

Yes, you *can* do a heuristic purge based on those two “dupe naming” patterns — but it is **not safe in the strict sense** (because those names are descriptive-only; you can absolutely have legit distinct items that match those patterns). The safe way is:

1) **generate a candidate list**
2) **move candidates to a quarantine folder on the same drive** (fast, reversible)
3) optionally hash-verify afterward
4) only then delete

Below are two concrete scanners (both write to files so they don’t “print off the screen”).

---

## A) Candidates: anything with trailing “ (1) / (2) / (3)” in folder or filename

This catches the common Windows copy-suffix.

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"

# Match any path component that ends with " (number)" optionally before extension.
# Examples: "Movie (2008) (1).mkv" or "/Show Name (2)/Season 01/..."
find "$ROOT" -print0 \
| python3 - <<'PY' > "$OUT"
import os, re, sys
pat = re.compile(r'(?:^|/)[^/]* \(\d+\)(?:\.[^/]*)?$')  # " (N)" at end of a path component
for b in sys.stdin.buffer.read().split(b'\0'):
    if not b: continue
    p = b.decode('utf-8', 'surrogateescape')
    if pat.search(p):
        print(p)
PY

echo "Wrote: $OUT"
wc -l "$OUT"
```

---

## B) Candidates: same base title, multiple years; keep the *earliest* year, quarantine the rest

This targets the “(2008) then dupes become (2009)/(2010)/(2011)” pattern. It operates at the **top-level movie folder** assumption: `.../movies/<Title (YYYY)>/...` (adjust if your layout differs).

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_year_bumped_folders.txt"

python3 - <<'PY' > "$OUT"
from pathlib import Path
import re
from collections import defaultdict

root = Path("/run/media/deck/20_TB/media_library")

# Heuristic: folder names like "Some Title (2008)"
rx = re.compile(r'^(?P<title>.+?) \((?P<year>\d{4})\)$')

# Map: (parent_dir, base_title) -> list of (year, folder_path)
groups = defaultdict(list)

# Scan all directories; if too slow, restrict depth or known movie root.
for d in root.rglob("*"):
    if not d.is_dir():
        continue
    m = rx.match(d.name)
    if not m:
        continue
    title = m.group("title").strip()
    year = int(m.group("year"))
    groups[(str(d.parent), title)].append((year, str(d)))

# For each title group with multiple years: keep the smallest year, quarantine the rest.
for (parent, title), items in sorted(groups.items()):
    if len(items) < 2:
        continue
    items.sort()  # by year
    keep_year, keep_path = items[0]
    # Only flag if years look like "bumped dupes": consecutive-ish within 5 years.
    years = [y for y,_ in items]
    if max(years) - min(years) <= 5:
        for y, p in items[1:]:
            print(p)
PY

echo "Wrote: $OUT"
wc -l "$OUT"
```

If this outputs way too much, it’s because your TV season folders also contain years or your library layout differs; then you restrict the scan to the movies root (e.g. `.../media_library/movies`).

---

## C) Quarantine move (reversible) — do *not* delete yet

This moves every path listed in a file to a quarantine directory **on the same drive**.

```bash
QUAR="/run/media/deck/20_TB/_QUARANTINE_DUPES_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$QUAR"

LIST="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"
# or: LIST="/run/media/deck/20_TB/dupe_candidates_year_bumped_folders.txt"

python3 - <<'PY'
import os, shutil
from pathlib import Path

quar = Path(os.environ["QUAR"])
lst  = Path(os.environ["LIST"])

with lst.open("r", encoding="utf-8", errors="surrogateescape") as f:
    paths = [line.rstrip("\n") for line in f if line.strip()]

# Move in stable order; preserve basename collisions by nesting under original absolute-ish path
for p in sorted(paths):
    src = Path(p)
    if not src.exists():
        continue
    rel = src.as_posix().lstrip("/")  # safe-ish namespace under quarantine
    dst = quar / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    print(f"MOVE: {src} -> {dst}")
    shutil.move(str(src), str(dst))
PY
```

Run it like:

```bash
export QUAR LIST
```

If you want **dry-run only**, change the script to print without `shutil.move(...)`.

---

## What you asked earlier: “did the scan tell quality differences between duplicates?”
Not reliably in the way you want. Your “(1)/(2)/(3)” and “year-bumped” cases are *filename heuristics*, not quality. Your operator report’s duplicate logic is authoritative when it’s comparing immutable fingerprints / evidence; **name-based deletion bypasses that.** Quarantine-first is the compromise.

---

## Recommendation
Start with **A ( (1)/(2)/(3) )**, because it’s the most obviously “copy artifact” pattern. Quarantine them, then re-run your operator on the reduced library and see what remains.

If you paste your actual root layout (e.g. `tv/`, `movies/` paths) I’ll tighten the year-bump scan so it doesn’t touch TV shows/seasons.

---

## Source user message `64dab0cb-6716-4156-a94e-5a44784bab3d`

how long is that first scan supposed to take? it is still going

---

## Source assistant message `e5168c93-84e6-470a-8675-15b59ed28dd9`

If you ran **Scan A** (the `find | python` “(1)/(2)/(3)” matcher), it should be:

- **I/O bound**
- Roughly proportional to total number of filesystem entries
- Typically **a few minutes per million paths** on a spinning disk
- Much faster on SSD

It does **not**:
- Open files
- Read file contents
- Hash anything

It only walks the directory tree and evaluates path strings.

---

### If it is still running “too long”

Most likely causes:

1. You are scanning the entire 20 TB volume, not just `media_library`
2. The drive is spinning rust + deep tree (millions of files)
3. You accidentally included the quarantine folder inside the scan root
4. There are network mounts or broken symlinks under that path

---

### Quick sanity check (non-destructive)

In another terminal, run:

```bash
ps aux | grep python
```

If it’s consuming near-0% CPU and high disk wait → pure disk traversal.

Then check rough file count:

```bash
find /run/media/deck/20_TB/media_library -type f | wc -l
```

If that returns something like:

- < 200k → scan should finish fairly quickly
- 1–5 million → expect several minutes
- 10M+ → could be 15–40+ minutes on HDD

---

### Faster alternative (same result, less overhead)

This avoids piping through Python and is typically faster:

```bash
ROOT="/run/media/deck/20_TB/media_library"
OUT="/run/media/deck/20_TB/dupe_candidates_suffix_parens.txt"

find "$ROOT" -regextype posix-extended \
  -regex '.* \([0-9]+\)(\.[^/]+)?$' \
  > "$OUT"

wc -l "$OUT"
```

That stays entirely inside `find`, which is written in C and much faster than piping millions of paths into Python.

---

If you tell me:

- HDD or SSD?
- Rough file count?
- Are you scanning the whole drive or only movies/tv?

I can estimate more precisely.
