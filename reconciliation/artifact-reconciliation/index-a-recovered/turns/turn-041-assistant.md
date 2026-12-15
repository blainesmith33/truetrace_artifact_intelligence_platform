## Assistant

Good. This is exactly the right place to pause and ask “are we missing anything before we start,” because Subsystem 1 is where ambiguity becomes permanent technical debt.

Within the scope of **Subsystem 1: Evidence & Fingerprinting Engine**, I have **several critical questions and a few targeted suggestions** that must be answered/locked before we enumerate evidence types and write extraction methods.

These are not “nice to have.” They are the items that determine whether your evidence is truly forensic-grade and cross-platform deterministic.

---

## Questions we must lock before writing the evidence inventory

### 1) What is the *canonical toolchain* we are allowed to depend on, per platform?
You said cross-platform (Windows, Linux, SteamOS). To keep determinism, we must specify whether the extractors are:

- **FFmpeg/ffprobe-based** everywhere (preferred), or
- platform-native (MediaInfo, DirectShow, etc.), or
- a hybrid with an abstraction layer.

If we do not lock this, “runtime” and “frame count” will silently differ between platforms due to library differences.

**We must choose a canonical baseline** such as:
- `ffprobe` as the authoritative probe (bundled/pinned version), and
- optional secondary probes for troubleshooting only.

---

### 2) What is the file identity boundary: do we hash the bytes exactly as stored?
You already intend full-file hash (BLAKE3). Good.

But we must lock:
- do we follow symlinks?
- do we hash the file contents only, or include path?
- do we hash alternate data streams (Windows ADS)?
- do we hash sparse files / network mounts the same way?

For forensic-grade behavior, the answer should be:
- hash **bytes only**, not filename/path
- record path separately as *non-authoritative* observation

---

### 3) Stream hashing: what exactly is being hashed?
“Stream-level hash” can mean three different things, and only one is stable:

1. hash of container packets (unstable across remux)
2. hash of decoded frames/samples (very expensive, but stable)
3. hash of elementary stream bitstream extracted from container (stable across container changes, but not across re-encodes)

You need to lock the definition, because Tier 2 duplicates depends on it.

My recommendation for v1.0:
- **Video/audio stream hash = hash of extracted elementary bitstream** (not decoded), with a canonical demux method.
- And explicitly label it “bitstream hash,” not “stream hash,” to avoid later confusion.

---

### 4) Runtime definition: which runtime is authoritative and how is it computed?
Runtime varies depending on:
- container duration vs stream duration
- start time offsets
- VFR timebases
- encoder delay and padding (audio)
- end-of-stream rounding

To avoid drift, you must define a deterministic rule hierarchy:

Example:
- Primary: video stream duration computed from frame count × timebase when frame count is reliable
- Secondary: container duration when stream duration unavailable
- Always record uncertainty and method

We must lock:
- what unit (ms)
- what tolerance policy expects (PolicySnapshot)
- what “uncertainty” means (±ms)

---

### 5) Frame count: what counts as a frame?
Frame count from ffprobe can differ between:
- `nb_frames` vs computed from packet count
- VFR streams where `nb_frames` is missing
- broken headers

We must lock:
- when frame count is “authoritative”
- when it is “unknown”
- when it becomes a failure mode

---

### 6) Perceptual fingerprints: are we doing this in v1.0 or deferring?
Perceptual fingerprints are usually:
- Tier B
- heuristic/platform-sensitive
- dependent on decode libraries and scaling

To preserve cross-platform determinism, we must decide:
- include in v1.0 but require pinned decoder/tool versions, OR
- defer perceptual to v1.1 until the Tier A spine is proven stable

My recommendation:
- include a *minimal Tier B* perceptual fingerprint in v1.0 but clearly label it heuristic/platform-sensitive with explicit uncertainty and never required for identity resolution.

---

### 7) Evidence store layout: are we freezing it now?
You showed the directory tree. It looks broadly correct, but I have one important note:

You should not have nested `evidence_store/evidence_store/...` (you already cleaned that up in the final tree). The final tree you displayed is good.

We should lock:
- where canonical objects are stored (e.g., `evidence_store/objects/<hash-prefix>/...`)
- where raw artifacts go (extractor outputs)
- where policy snapshots live (config/policies)

This matters because EvidenceObjects reference `raw_signal_locator` and you want stable pointers.

---

## Suggestions before we begin the evidence type inventory

### A) Add a “Canonical Extractor Stack” section to Subsystem 1
This should state:

- primary tools (ffprobe/ffmpeg, blake3)
- version pinning requirement (store tool version + binary hash in extractor fields)
- “secondary tools are non-authoritative troubleshooting only”

This single section prevents a lot of cross-platform drift.

---

### B) Add “Normalization Rules v1.0” as a locked subsection
You already mentioned “normalization & command signatures,” but it’s not written.

We must lock:
- canonical demux method for elementary stream extraction
- canonical JSON output mode for ffprobe
- normalization of numeric precision (ms, Hz, etc.)
- handling of missing fields (explicit Evidence Gap Objects)

---

### C) Add explicit “Fast Scan” vs “Deep Scan” definitions
You have headings (“fast scan pipeline,” “standard scan pipeline,” “deep scan pipeline”) but they aren’t defined.

We need to lock:
- which evidence types are collected in each mode
- that missing probes in fast scan generate explicit “missing_probe” evidence gaps
- that downstream subsystems can require “deep scan” evidence before resolution

This prevents later behavior like “fast scan accidentally resolves identity.”

---

## What we should do next (still inside Subsystem 1)

If you accept the above, the next step is:

1) Freeze:
   - canonical extractor stack
   - normalization rules v1.0
   - scan modes (fast/standard/deep)

2) Then do what you asked for:
   - enumerate **all evidence types** and for each:
     - extraction method (exact commands/parsing)
     - stability guarantees
     - failure modes
     - tier classification
     - caching key

---

## Minimal “LOCKED ADDENDUM” I recommend you paste into Subsystem 1 now

If you want a ready copy/paste block, here is the exact text to add (this closes the biggest gaps before we enumerate evidence):

### 🔒 Subsystem 1 — LOCKED ADDENDUM: Canonical Extractor Stack & Normalization (v1.0)

- **Canonical toolchain (cross-platform):**  
  Subsystem 1 SHALL use a pinned, versioned, and hash-identified extractor stack. Primary extractors are authoritative only when their `extractor.binary_hash` and `extractor.version` are recorded.  
  Recommended primary stack (v1.0): `blake3` for file hashing; `ffprobe`/`ffmpeg` for stream probing and demux; all invoked with deterministic flags and JSON output where applicable.

- **Tool pinning:**  
  Any change in extractor binary, version, or config MUST produce a new EvidenceObject ID. Toolchain drift is treated as evidence drift.

- **Normalization rules (v1.0):**  
  Evidence extraction MUST be performed with canonical commands and normalized outputs:
  - durations expressed in integer milliseconds (`runtime_ms`)
  - numeric precision normalized deterministically
  - missing probe results MUST emit explicit Evidence Gap EvidenceObjects (no implicit absence)
  - stream hashes MUST declare what is hashed (container packets vs elementary bitstream vs decoded samples); Tier 2 requires the canonical “elementary bitstream hash” definition

- **Scan modes (v1.0):**  
  The subsystem SHALL support deterministic scan profiles:
  - **Fast Scan:** minimal Tier A evidence (file hash + basic container probe). Missing deeper probes MUST be explicitly recorded as evidence gaps.
  - **Standard Scan:** includes Tier A runtime, stream info, stream hashes where feasible.
  - **Deep Scan:** includes structural signatures and Tier B perceptual fingerprints (if enabled). Deep Scan is required before any Tier 3 duplicate classification.

---

If you confirm these items are acceptable as the starting constraints, we can proceed immediately to your requested inventory.

If you do not want to “confirm,” I will proceed anyway using the safest defaults:
- pinned ffprobe/ffmpeg + blake3
- elementary bitstream hashes for streams
- runtime in ms with explicit method + uncertainty
- fast/standard/deep scan as defined above

