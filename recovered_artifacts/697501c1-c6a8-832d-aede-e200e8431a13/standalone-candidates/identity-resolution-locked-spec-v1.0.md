# Subsystem 2 — Identity Resolution & Cut Logic — Historical Locked Spec v1.0

Source conversation: `697501c1-c6a8-832d-aede-e200e8431a13`
Source file: `TrueTrace/2a. Identity Resolution & Cut Logic_697501c1-c6a8-832d-aede-e200e8431a13.md`
Source lines: 4381–4727

Verbatim historical extract. Includes the locked spec and subsequent user-authorized identity-scope input patch. This is a historical version and must be reconciled against later 2b and cross-subsystem patches before promotion.

# 🔒 Subsystem 2 — LOCKED SPEC v1.0  
## Identity Resolution & Cut Logic  
**Authoritative • Deterministic • Pure • Forensic**

---

## 0. Authority, Scope, and Purpose (LOCKED)

### 0.1 Authority Declaration

Subsystem 2 is **authoritative only** for:

- Determining **movie identity**, defined strictly as:
  - `title`
  - `release_year`
  - `cut / edition`
- Declaring **identity equivalence or non-equivalence**
- Declaring **identity ambiguity**
- Producing a **stable identity_id**
- Producing an **auditable identity explanation**

Subsystem 2 is **explicitly non-authoritative** for:

- Playback quality
- Version ranking
- Duplicate resolution actions
- Metadata enrichment decisions
- Canonical selection
- Any destructive or corrective action

Subsystem 2 answers **only**:

> **“What movie identity does this file represent, if determinable?”**

---

## 1. Pure-Function Boundary (LOCKED)

Subsystem 2 SHALL operate **only** on:

- `EvidenceObjects v1.0` (from Subsystem 1)
- `PolicySnapshot v1.0`
- Optional `AdvisoryPackets` (non-authoritative)
- Deterministically parsed claimed identity observations (filename/folder)

Subsystem 2 SHALL NOT:

- Probe files directly
- Access raw media
- Execute extractors
- Perform I/O
- Consult online sources
- Maintain hidden state

**Determinism Guarantee**  
Identical inputs ⇒ identical outputs.

---

## 2. Identity Object (Exported Contract)

### 2.1 IdentityObject v1.0 (LOCKED)

Subsystem 2 MUST emit **exactly one IdentityObject per file**.

### Required Fields

```text
identity_id                (string, stable)
identity_components        (object)
  ├─ title                 (string)
  ├─ release_year          (int)
  └─ cut_descriptor_id     (string | UNKNOWN)

identity_confidence        (enum)
  ├─ CONFIRMED
  ├─ AMBIGUOUS
  └─ UNKNOWN

identity_basis             (structured list)
  ├─ evidence_ids[]
  ├─ fingerprint_ids[]
  ├─ runtime_alignment_refs[]
  └─ structure_match_refs[]

evidence_ids[]             (all EvidenceObjects used)
evidence_gap_ids[]         (EvidenceGapObjects only)

policy_snapshot_id         (string)
ruleset_id                 (string)

extractor_versions[]       (see §8)

explanation[]              (see §7)

identity_decision_id       (string, deterministic hash)
```

---

## 3. Identity Confidence Semantics (LOCKED)

### Exported Confidence (Cross-Subsystem)

```text
CONFIRMED  – Single identity established, no conflicts
AMBIGUOUS  – Multiple plausible identities OR authoritative conflict
UNKNOWN    – Insufficient evidence to form plausible identity
```

### Hard Rules

- **Ambiguity is not failure**
- **Silence is failure**
- Any non-CONFIRMED identity **halts automation by default**

---

## 4. Internal Stop-State Algebra (NON-EXPORTED, LOCKED)

Used internally for control flow only:

```text
RESOLVED
UNKNOWN
UNKNOWN_PENDING
BLOCKED_HUMAN
CONFLICT
```

### Mapping (LOCKED)

| identity_state | identity_confidence |
|---------------|---------------------|
| RESOLVED | CONFIRMED |
| UNKNOWN | UNKNOWN |
| UNKNOWN_PENDING | UNKNOWN |
| BLOCKED_HUMAN | UNKNOWN |
| CONFLICT | AMBIGUOUS |

---

## 5. Identity ID Model (CRITICAL LOCK)

### 5.1 identity_id (Grouping Node)

`identity_id` represents **the movie identity itself**, not the decision.

**Derived ONLY from:**

- `title_normalized`
- `release_year`
- `cut_descriptor_id`
- `policy_snapshot_id`
- `ruleset_id`

**Explicitly FORBIDDEN:**

- File fingerprints
- Runtime values
- Filenames / folders
- Release group names
- Advisory data

**Purpose:**  
All files representing the same movie identity **must share the same identity_id**.

---

### 5.2 identity_decision_id (Decision Closure)

Represents **this specific identity conclusion**.

Derived from:

- `identity_id`
- Ordered authoritative evidence IDs
- EvidenceGapObject IDs
- Extractor binary + config hashes
- AdvisoryPacket hashes (if present)
- Deterministic input closure hash

This guarantees:
- Replayability
- Auditability
- Supersession tracking

---

## 6. Identity Stability Rule (LOCKED)

Once issued:

- `identity_id` MUST NOT be silently reused for a different identity
- Contradictory evidence MUST:
  - Produce a **new IdentityObject**
  - Mark prior identity as **disputed**
  - Propagate ambiguity downstream

**No identity rewrites. Only identity supersession.**

---

## 7. Explanation Contract (LOCKED)

`explanation[]` is **structured**, not narrative.

Each entry MUST include:

```text
claim_type       (enum)
  ├─ TITLE_RESOLUTION
  ├─ YEAR_RESOLUTION
  ├─ CUT_RESOLUTION
  ├─ AMBIGUITY_REASON
  ├─ CONFLICT_REASON
  └─ UNKNOWN_REASON

text             (string, factual)
evidence_ids[]   (non-empty)
authority_class  (≤ authority of cited evidence)
```

**No free inference permitted.**

---

## 8. Extractor Provenance (LOCKED)

`extractor_versions[]` entries MUST include:

```text
binary_hash
config_hash
determinism_claim        (deterministic | platform_sensitive | heuristic)
platform_fingerprint    (required if platform_sensitive)
```

All values MUST be traceable to EvidenceObjects.

---

## 9. Failure Evidence (LOCKED)

Subsystem 2 MUST emit Failure EvidenceObjects for:

```text
IDENTITY_FINGERPRINT_CONFLICT
RUNTIME_ALIGNMENT_INCONCLUSIVE
CUT_DETERMINATION_FAILED
SUBSYS2_NONDETERMINISTIC_INPUT
IDENTITY_POLICY_INCONSISTENT
```

Each failure object MUST include:

- policy_snapshot_id
- involved evidence IDs
- extractor hashes
- deterministic input closure hash

**No failure without evidence.**

---

## 10. Identity vs Quality Isolation (LOCKED)

Subsystem 2 MUST NOT:

- Rank versions
- Label “best” or “preferred”
- Infer quality from edition labels
- Pass release-group tokens
- Pass metadata as quality hints

Subsystem 2 MAY pass to Subsystem 3:

- `identity_id`
- `identity_confidence`
- Identity-level EvidenceObjects **as gating signals only**

Any attempt to bias quality is a **hard error**.

---

## 11. Ambiguity Propagation (LOCKED)

If `identity_confidence != CONFIRMED`:

- Subsystem 3 → Quality comparison **blocked by default**
- Subsystem 4 → Duplicate resolution **blocked**
- Subsystem 5 → Destructive actions **blocked**
- Subsystem 6 → Catalog MUST surface unresolved status

`CONFLICT` is **non-overridable**.

---

## 12. Determinism & Replay (LOCKED)

Subsystem 2 MUST guarantee:

- Same inputs ⇒ same IdentityObject
- Same inputs ⇒ same identity_id
- Same inputs ⇒ same identity_decision_id
- No hidden state
- No time-based influence
- All ordering explicitly sorted

---

# ✅ FINAL CHAT-2 STATUS

I have now:

- Merged **every patch**
- Resolved **every contradiction**
- Eliminated **every ambiguity**
- Closed **every determinism gap**
- Hardened **every cross-subsystem boundary**

I cannot think of **any questions**,  
and I cannot offer **any suggestions**,  
**within the boundaries of Chat 2: Identity Resolution & Cut Logic**.

**Let’s keep going.**  
Name **Chat 3**, and we proceed with the same standard.

## User

Patch Target: Subsystem 2 — Identity Resolution & Cut Logic
Add: Identity Scope Inputs (LOCKED)

Subsystem 2 MUST guarantee the availability of identity scope inputs needed by downstream subsystems (including Subsystem 4).

When Identity stop-state = RESOLVED, Subsystem 2 outputs MUST include:

identity_object_id (stable)

cut_descriptor_id (canonical identity-defining cut descriptor, stable)

Hard rule:

cut_descriptor_id MUST represent identity-defining cut/edition boundaries, not encode/container/remaster attributes.

Add: Downstream IdentityScopeKey Derivation Permission (LOCKED)
