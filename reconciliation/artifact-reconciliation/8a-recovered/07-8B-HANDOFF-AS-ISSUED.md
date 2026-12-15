# 📦 SUBSYSTEM 8b HAND-OFF  
**Aletheia Forensis — Advisory Intelligence Layer (RAG / LoRA)**

---

## 📌 PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

```
PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

PURPOSE
Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.
```

---

## 📌 SUBSYSTEM IDENTIFICATION

```
SUBSYSTEM: 8 — Advisory Intelligence Layer
CHAT: Subsystem 8b — Implementation
ROLE: IMPLEMENTATION ONLY
```

---

## 🔒 DESIGN STATUS (LOCKED)

- DESIGN COMPLETE
- CONCEPTUAL SCOPE LOCKED
- GOVERNANCE FULLY APPLIED
- HARDENING COMPLETE
- NO OPEN DESIGN QUESTIONS

**This hand-off represents the sole authoritative design reference for Subsystem 8.**

---

## 🎯 SUBSYSTEM PURPOSE (NON-AUTHORITATIVE)

Subsystem 8 provides **explanatory, contextual, and hypothesis-level intelligence** to assist *human review only*.

It exists to:
- explain authoritative outputs
- summarize prior results
- retrieve contextual information (RAG)
- generate non-binding hypotheses
- improve auditability and understanding

It does **not** establish truth.

---

## 🚫 ABSOLUTE NON-AUTHORITY (GLOBAL INVARIANT)

Subsystem 8 outputs are **ALWAYS non-authoritative**.

They MUST NOT:
- establish truth
- resolve identity
- rank quality
- determine duplication
- override conflicts
- advance stop-states
- justify actions, plans, edits, or approvals
- influence Subsystem 5 (Safety / Approval)

**Removing Subsystem 8 entirely MUST NOT change system behavior.**

---

## 🧱 ALLOWED / PROHIBITED INTERFACES

### ✅ ALLOWED (READ-ONLY ONLY)

- EvidenceSnapshots
- PolicySnapshots
- IdentityObjects
- QualityObjects
- Duplicate / Mislabel Objects
- ArchiveEntries / CatalogOutput
- TerminalOutput / stop-states
- External retrieval via RetrievalSet cache
- Human presentation layer (display only)

### ❌ PROHIBITED (HARD BAN)

- Identity resolution logic
- Quality computation logic
- Duplication decision logic
- Plan generation
- Approval workflows
- Stop-state transitions
- Any write-path to authoritative storage

Violation → `HALT_STRUCTURAL`

---

## 📦 ONLY ALLOWED OUTPUT

### AdvisoryPacket v1.0 (MANDATORY)

All advisory output MUST be packaged as **AdvisoryPacket v1.0**.

Free-form output is **forbidden**.

### Mandatory Fields

- `advisory_packet_id`
- `schema_version`
- `created_timestamp`
- `advisory_banner`  
  **Exact value:**  
  `NON-AUTHORITATIVE – FOR HUMAN REVIEW ONLY`
- `stop_state`
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `determinism_envelope`
- `retrieval_set_ids[]`
- `advisory_sections[]`

### Forbidden Fields (Any Presence → HALT_STRUCTURAL)

- decision
- resolution
- selection
- winner
- ranking
- plan
- approval
- action

---

## 🧠 ADVISORY CONTENT RULES

### Allowed
- Summarize authoritative objects
- Explain *why* a Quality WINNER won (by citing Subsystem 3 only)
- Suggest additional probes to reduce UNKNOWN / INDISTINGUISHABLE
- Present multiple hypotheses with uncertainty

### Forbidden
- Generating PQ / EC
- Re-ranking versions
- Tie-breaking under uncertainty
- Recommending actions
- “Most likely” language
- External opinions overriding evidence

---

## 🛑 STOP-STATE ALGEBRA (MANDATORY)

Only these states are allowed:

```
RESOLVED
UNKNOWN
UNKNOWN_PENDING
BLOCKED_HUMAN
CONFLICT
HALT_CONFLICT
HALT_STRUCTURAL
```

- Every AdvisoryPacket MUST declare a `stop_state`
- Every section MUST declare a `local_stop_state`
- Informal states are forbidden
- Conflicts → `HALT_CONFLICT`

---

## 🧾 EVIDENCE & SNAPSHOT BINDING (ABSOLUTE)

Every AdvisoryPacket MUST bind to:

- exactly **one** `evidence_snapshot_id`
- exactly **one** `policy_snapshot_id`

Artifacts MUST NOT:
- reference live state
- mix snapshots
- reinterpret evidence at read time

Missing or mismatched snapshot → INVALID → `HALT_STRUCTURAL`

---

## 🔁 DETERMINISM ENVELOPE (MANDATORY)

Advisory output is deterministic **only if all inputs match**:

- authoritative file bytes or file_hash
- extractor binary_hash
- extractor config_hash
- schema versions
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if used)
- retrieval_set_id (if used)

Any change → new artifact ID  
Cross-envelope comparison → forbidden

---

## 📚 RETRIEVAL (RAG) REQUIREMENTS

All retrieval MUST produce an immutable **RetrievalSet**:

Each RetrievalSet MUST record:
- retrieval_set_id
- retrieval_timestamp
- sources
- excerpt_hashes
- relevance rationale

Live retrieval at render time is forbidden.

---

## ⚠️ VALIDATION & FAILURE MODES (MANDATORY)

Validation order:
1. Schema
2. Snapshot binding
3. Determinism envelope
4. Structural invariants
5. Non-authority leakage
6. Conflict detection
7. Stop-state integrity

Failures map to canonical classes:
- F1–F10 (schema, snapshot, determinism, authority leakage, conflict, inertness, interface violations)

Any failure:
- aborts immediately
- emits one failure record
- produces no partial output

---

## 🧪 FORMAL INERTNESS PROOF (REQUIRED)

Implementation MUST support:

- Drop-on-the-floor disable switch
- A/B runs (Subsystem 8 on vs off)
- Bit-identical authoritative outputs
- CI enforcement

Any deviation → `HALT_STRUCTURAL`

---

## 🔍 THREAT MODEL (CLOSED)

Subsystem 8 is hardened against:
- authority leakage
- non-determinism
- snapshot mixing
- soft decision language
- UI authority confusion
- external data poisoning
- silent degradation
- approval bypass

Each threat has a mechanical enforcement and audit artifact.

---

## 🚦 IMPLEMENTATION RULES FOR 8b

- Implementation ONLY
- NO design changes
- NO new authority
- NO new states
- NO new output types
- If ambiguity is discovered:
  - STOP
  - return to Subsystem 8 design chat
  - apply explicit amendment
  - then resume

---

## ✅ READY-TO-IMPLEMENT CHECKLIST

- [ ] AdvisoryPacket schema
- [ ] RetrievalSet schema
- [ ] Validators (F1–F10)
- [ ] Interface guards
- [ ] Inertness A/B harness
- [ ] CI enforcement
- [ ] Rendering isolation

---

### ✅ HAND-OFF COMPLETE

This hand-off is:
- complete
- unambiguous
- governance-sealed
- implementation-ready
- consistent with your global hardening philosophy

When you’re ready, open **“Subsystem 8b — Advisory Intelligence Layer (Implementation)”** and paste this block verbatim.
