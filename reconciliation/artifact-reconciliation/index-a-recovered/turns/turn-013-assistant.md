## Assistant

Proceeding to **Step 3**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 1: Evidence & Fingerprinting Engine**. This freezes extractor behavior, determinism guarantees, failure semantics, caching, and traceability so every downstream subsystem can rely on EvidenceObjects without reinterpretation.

---

# 🔒 STEP 3 — SUBSYSTEM 1: EVIDENCE & FINGERPRINTING ENGINE  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 1 is the **sole producer of authoritative local evidence**.  
It extracts raw, verifiable signals from media files and emits immutable **EvidenceObjects v1.0**.

It answers only:

> “What do we know about this file, directly and provably?”

It never infers identity, quality, duplication, or actions.

---

## INPUTS (STRICT)

- File bytes (read-only)
- PolicySnapshot v1.0
- Extractor binaries + configs (pinned)

No online sources. No metadata inference.

---

## OUTPUTS (STRICT)

- EvidenceObject v1.0 instances (Tier A or Tier B only)
- Structured failure EvidenceObjects when extraction fails
- Explicit evidence gaps (missing probes)

---

## EXTRACTOR INVENTORY (v1.0)

### Tier A — Direct Measurement (Authoritative)

**File / Container**
- Full-file cryptographic hash (BLAKE3)
- File size (bytes)
- Container structure (tracks, offsets)

**Video Stream**
- Video stream hash (normalized elementary stream)
- Resolution (width × height)
- Bit depth
- HDR metadata (presence + static fields)
- Frame count (exact)
- Timebase parameters

**Audio Stream**
- Audio stream hash (normalized)
- Codec
- Channel layout
- Integrity checks (dropouts, decode errors)

**Temporal / Structural**
- Runtime (milliseconds, exact computation path declared)
- Chapter structure (if present)
- Scene change signature (deterministic algorithm)

### Tier B — Derived Local Inference (Constrained)

**Perceptual**
- Perceptual video fingerprint
- Perceptual audio fingerprint

Tier B extractors:
- must declare heuristic nature
- must never override Tier A
- may lower EC if conflicting or unstable

---

## DETERMINISM GUARANTEES

Each extractor MUST declare `determinism_claim`:

- **deterministic**  
  Same file bytes + same extractor + same policy ⇒ identical EvidenceObject

- **platform_sensitive**  
  Output may vary across OS/CPU; platform fingerprint recorded

- **heuristic**  
  Approximate by nature; uncertainty required; Tier B only

**Rule:**  
Only deterministic or platform_sensitive extractors may produce Tier A evidence.

---

## CANONICAL EXTRACTION RULES

1. **Isolation**
   - Extractors run in a read-only sandbox
   - No network access
   - No environment leakage beyond declared config

2. **Normalization**
   - Streams normalized before hashing (codec-safe rules)
   - Numeric precision normalized per schema
   - Timebases converted to declared units

3. **Canonical Serialization**
   - EvidenceObject serialized with sorted keys
   - Stable numeric formatting
   - UTF-8, no locale influence

4. **Hashing**
   - `evidence_id = HASH(canonical_serialization)`
   - Any change ⇒ new EvidenceObject

---

## FAILURE SEMANTICS (MANDATORY)

Every extractor must emit **one of**:

- a valid EvidenceObject, or
- a failure EvidenceObject with `failure_modes[]`

### Failure Severity Rules

- **INFO**: Non-critical (e.g., optional stream absent)
- **DEGRADED**: Evidence produced but with reduced confidence
- **FATAL**: Evidence not produced

**FATAL** failures:
- lower EC downstream
- may trigger PENDING or HALT_STRUCTURAL states (per Step 2)

Silent failure is forbidden.

---

## EVIDENCE GAP DECLARATION

If a probe is not run or not applicable, Subsystem 1 must emit an explicit **Evidence Gap Record** (EvidenceObject with `failure_mode=INFO` and `claim_type=missing_probe`).

Downstream subsystems must never guess whether evidence “should exist.”

---

## CACHING & REUSE (DETERMINISTIC)

EvidenceObjects are cacheable by:

```
(file_hash, extractor_binary_hash, config_hash, policy_snapshot_id)
```

If all keys match:
- extractor must not re-run
- cached EvidenceObject reused verbatim

Cache invalidation occurs only when any key changes.

---

## PLATFORM VARIANCE RULES

When `determinism_claim = platform_sensitive`:
- platform fingerprint (OS, arch, codec lib versions) is recorded
- confidence must reflect variance
- conflict semantics apply only if policy allows cross-platform comparison

---

## NON-GOALS (ENFORCED)

Subsystem 1 MUST NOT:
- infer identity
- rank quality
- compare files
- decide duplicates
- consult online data
- suppress failures
- reinterpret prior evidence

---

## AUDIT REQUIREMENTS

For every EvidenceObject, record:

- extractor identity + version
- binary hash
- config hash
- policy_snapshot_id
- platform fingerprint (if applicable)
- creation timestamp

This enables full forensic replay.

---

## DEFINITION OF DONE (v1.0)

Subsystem 1 is considered **locked** when:

- All extractor types are enumerated
- Determinism is declared per extractor
- Failure modes are exhaustive and structured
- EvidenceObjects are immutable and cacheable
- Downstream subsystems can rely on evidence without reinterpretation

---

## NEXT STEP

**Step 4: Harden Subsystem 2 — Identity Resolution & Cut Logic**

This will lock:
- identity hypothesis generation
- cut/edition ontology usage
- confidence mapping
- ambiguity vs conflict handling
- IdentityObject schema compliance

When ready, say:

**“Proceed to Step 4.”**

