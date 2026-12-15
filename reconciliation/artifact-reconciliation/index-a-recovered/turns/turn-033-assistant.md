## Assistant

Understood. In that case, we should not re-do work you have already completed.

Given you already applied the patch content to each subsystem chat, the next highest-value step is a **forensic consistency audit**: verify that each chat now contains (and does not contradict) the global contracts and that no subsystem accidentally redefines terms, introduces new states, or weakens safety.

Because I cannot see your edited chats in this conversation, I cannot literally “diff” them. What I can do immediately, without asking you to re-paste everything, is provide a **forensic-grade audit checklist** that you can run chat-by-chat. It is designed to catch the exact failure modes that create drift later.

If you want, you can then paste only the *sections that fail* the checklist, and I will draft precise replacement text. But even without that, this checklist will get you to “crystal clear and flawless.”

---

## Forensic Consistency Audit Checklist

### A. Global Contract Presence (all subsystem chats)
Each subsystem chat must explicitly reference these as **authoritative and locked** (not “recommended”):

- EvidenceObject v1.0 contract
- PolicySnapshot v1.0 contract
- Conflict Semantics & Stop-State Algebra v1.0
- Canonical serialization + hashing rule
- “Any mismatch ⇒ hard stop” language

Failure mode to catch: a subsystem restates the contract in slightly different words and introduces drift.

---

### B. Object Schema Compliance (subsystem-specific outputs)
Verify each subsystem defines its output object(s) with:

- `schema_version`
- stable `*_id` = hash(canonical serialization)
- `policy_snapshot_id`
- `created_utc`
- upstream object IDs (evidence/identity/quality/etc.)
- “validate before persistence; invalid = hard error”

Failure mode: “we output a report” but not a formal object; traceability breaks.

---

### C. Stop-State Integrity (no new states anywhere)
Across all chats, confirm only these states exist and are used consistently:

- RESOLVED
- UNKNOWN
- UNKNOWN_PENDING
- BLOCKED_HUMAN
- CONFLICT
- HALT_CONFLICT
- HALT_STRUCTURAL
- PENDING (if you kept it distinct) — but ensure it maps cleanly to UNKNOWN_PENDING

Failure mode: a subsystem invents “PARTIAL,” “LIKELY,” “SOFT CONFLICT,” etc.

---

### D. Conflict Algebra Correctness
Confirm the formal conflict definition is repeated *verbatim* or referenced without modification:

Conflict requires:
- same `claim_type`
- same `mutual_exclusion_group`
- mutually exclusive values
- authority tier threshold met
- confidence threshold met

Failure mode: someone later changes “conflict means runtime mismatch” and starts halting incorrectly.

---

### E. Determinism Envelope Declared Everywhere
Each chat must say that determinism requires identical:

- file bytes (or file hash identity)
- extractor versions/configs
- schema versions
- policy snapshot
- model hashes (if any)
- retrieval cache IDs (advisory)

Failure mode: “it should be deterministic” but inputs are not scoped, leading to “same run different answer.”

---

## Subsystem-Specific Audit Items

### Subsystem 1 (Evidence)
- Every EvidenceObject includes `claim_type` and `mutual_exclusion_group`
- Failure modes are structured; no silent failure
- Evidence gap objects exist for “probe not run”
- Cache key is explicitly defined
- `determinism_claim` is required per extractor

Common drift: stream hashing normalization not specified or changes quietly.

---

### Subsystem 2 (Identity)
- IdentityObject includes rejected hypotheses list
- CutDescriptor is formal (not free-text)
- Explicit rule: restoration/mastering ≠ new identity unless structural change
- No “best guess” paths; UNKNOWN and BLOCKED_HUMAN handled

Common drift: allowing advisory metadata to “confirm identity.”

---

### Subsystem 3 (Quality)
- PQ monotonicity enforced mechanically (downgrade attempt = hard error)
- EC penalty table is policy-driven and itemized in output
- INDISTINGUISHABLE is an explicit outcome

Common drift: using bitrate/codec labels as a proxy for PQ.

---

### Subsystem 4 (Dedupe/Mislabel)
- Tier 1/2/3 requirements are enumerated and checked
- Tier 3 forbidden unless identity RESOLVED and no conflicts
- UNKNOWN is first-class with missing requirements listed
- Correction plans are strictly dry-run objects

Common drift: “same runtime ⇒ duplicate” without multiple signals.

---

### Subsystem 5 (Safety/Approval)
- Plan hash + evidence snapshot binding is explicit
- Policy snapshot binding is explicit
- Invalidation on any upstream change is explicit
- RejectionRecord exists

Common drift: approvals “carry forward.”

---

### Subsystem 6 (Archive)
- ArchiveEntry includes complete traceability block (object IDs)
- Unresolved list includes stop_state and blocking object IDs
- Naming proposals are always dry-run and approval-gated

Common drift: hiding unresolved items for “clean catalog.”

---

### Subsystem 7 (Editing)
- Edits are timelines with evidence IDs and confidence
- Permanent edits never overwrite originals
- Edited outputs are segregated and do not enter dedupe/quality loops

Common drift: edited variants accidentally treated as canonical.

---

### Subsystem 8 (Advisory)
- Only output is AdvisoryPacket
- Retrieval sets are cached with excerpt hashes and retrieval_set_id
- Conflicting advisory hypotheses must be flagged and must defer

Common drift: advisory starts “confirming” identity.

---

## The Fastest Way to Continue “Step by Step”
Since you already patched, the cleanest next step is:

1) You run the checklist quickly.
2) Tell me **which subsystem(s) had any failures**, even just in a short list like:
   - “Subsystem 2: missing rejected_hypotheses”
   - “Subsystem 5: approval invalidation wording not present”
3) I will then produce **exact replacement/insert blocks** for just those failing parts—no rework elsewhere.

If you prefer not to do even that, paste **one subsystem chat at a time** (starting with Subsystem 1), and I will do a line-by-line forensic audit and return a “PASS / FAIL + exact patch text” result.

Which approach do you want:
- **Checklist-driven (you tell me failures)**, or
- **You paste Subsystem 1 first and I audit it**?

