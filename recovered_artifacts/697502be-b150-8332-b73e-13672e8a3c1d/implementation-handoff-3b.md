Understood. Below is a **clean, authoritative copy/paste block** to start **Chat 3b — Subsystem 3 Implementation**, containing **only what must carry forward** from this design chat.

This block **assumes**:
- Design is complete
- Governance is locked
- Chat 3 is frozen
- Chat 3b is **implementation-only**

---

```
PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 3 — Quality Assessment (PQ / EC)
CHAT: Subsystem 3b — IMPLEMENTATION (AUTHORITATIVE)

STATUS:
- DESIGN COMPLETE
- GOVERNANCE LOCKED
- THIS CHAT IS FOR IMPLEMENTATION ONLY

AUTHORITATIVE DESIGN SOURCE:
- Subsystem 3 Design / Specification Chat (Chat 3)
- No new design decisions permitted here
- Any deviation requires reopening Chat 3 explicitly

────────────────────────────────────────
CORE PURPOSE (LOCKED)
────────────────────────────────────────
Subsystem 3 determines objective audiovisual quality for files of the
same movie identity, using only authoritative, immutable evidence.

It answers:
“Given the same movie identity, which version is better, and why?”

It does NOT:
- determine identity
- detect duplicates
- perform actions
- use metadata as a quality proxy
- force decisions under uncertainty

────────────────────────────────────────
GLOBAL GOVERNANCE (APPLIES IN FULL)
────────────────────────────────────────
The following governance rules are fully enforced:

- Evidence Snapshot Binding (LOCKED)
- Schema Compatibility & Version Enforcement (LOCKED)
- Stop-State Algebra (LOCKED)
- Authoritative vs Descriptive Data (LOCKED)
- Advisory Non-Authority (LOCKED)
- Determinism Envelope & Reproducibility (LOCKED)
- No Raw Logs as Authority (LOCKED)

────────────────────────────────────────
QUALITY MODEL (LOCKED)
────────────────────────────────────────

Playback Quality (PQ):
- Objective, ordinal: HIGH | MEDIUM | LOW | UNKNOWN
- Derived ONLY from authoritative EvidenceObjects
- Visual quality dominates audio quality
- Monotonic: once assigned, PQ MUST NOT downgrade
- Downgrade attempt ⇒ HARD_STOP (PQ_MONOTONICITY_VIOLATION)

Evidence Completeness (EC):
- Penalty-based confidence measure
- Driven entirely by PolicySnapshot (no hardcoded penalties)
- Penalizes missing probes, ambiguity, unreadable streams, conflicts
- EC may change as evidence changes

────────────────────────────────────────
PQ SIGNAL ENUMERATION (LOCKED)
────────────────────────────────────────

Visual PQ signals (dominant):
- Resolution & sampling
- Dynamic range & color fidelity (HDR, bit depth, transfer)
- Compression / encode fidelity (only when authoritatively reported)
- Structural correctness (primary stream presence)
- Observable defects (decode errors, corruption)

Audio PQ signals (secondary):
- Codec fidelity
- Channel layout
- Sample rate / bit depth (when meaningful)
- Integrity defects (dropouts, decode errors)

PROHIBITED:
- filenames, paths, metadata tags
- file size or bitrate as proxy (unless policy allows narrowly)
- release/source labels
- advisory or heuristic scores

Minimum evidence required per channel; otherwise PQ = UNKNOWN.

────────────────────────────────────────
COMPARISON RULES (LOCKED)
────────────────────────────────────────
When comparing files of the same identity:

1. If PQ is decisively different → higher PQ wins
2. If PQ equal or not comparable → higher EC wins
3. If PQ and EC both equal → INDISTINGUISHABLE
4. If evidence insufficient → UNKNOWN

Allowed outcomes:
- WINNER
- LOSER
- INDISTINGUISHABLE
- UNKNOWN

No forced winner under ambiguity.

────────────────────────────────────────
SAFETY-COMPATIBLE OUTPUTS (LOCKED)
────────────────────────────────────────
QualityObjects MUST be safe for Subsystem 5 consumption.

QualityObjects MUST declare:
- evidence_ids
- evidence_snapshot_id
- policy_snapshot_id
- comparison outcome
- safety_disposition ∈ { SAFE_FOR_ACTION, REQUIRES_ESCALATION }

Ambiguity, insufficiency, or conflict ⇒ REQUIRES_ESCALATION.

Subsystem 5 may only approve actions when consuming QualityObjects
that are unambiguous, authoritative, and escalation-free.

────────────────────────────────────────
IMPLEMENTATION CONSTRAINTS
────────────────────────────────────────
- Advisory data MUST NOT influence PQ, EC, comparisons, or rankings
- Removing advisory functionality MUST NOT change behavior
- All artifacts MUST validate schema_version strictly
- All artifacts MUST bind determinism envelope inputs
- All failures MUST map to authoritative stop-states

END OF TRANSFER BLOCK
```

---

This is the **only block** that should be pasted into **Chat 3b**.

From that point forward:
- I will not suggest design changes
- I will not reopen governance
- I will only help you **implement exactly this**

When you’re ready, open **Subsystem 3b** and paste this block verbatim.