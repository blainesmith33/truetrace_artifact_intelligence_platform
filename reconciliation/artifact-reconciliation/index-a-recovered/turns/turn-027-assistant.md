## Assistant

Proceeding to **Step 10**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 8: Advisory Intelligence Layer (RAG / LoRA)**. This subsystem is explicitly boxed so it can *assist cognition* without ever contaminating truth, authority, or determinism. It is intentionally weaker than every other subsystem.

---

# 🔒 STEP 10 — SUBSYSTEM 8: ADVISORY INTELLIGENCE LAYER (RAG / LoRA)  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 8 provides **non-authoritative cognitive assistance** to humans reviewing Aletheia Forensis outputs.

It exists to:

- retrieve relevant supporting information (RAG),
- recall prior project artifacts, reports, and decisions,
- suggest hypotheses or alternative explanations,
- suggest next evidence to collect,
- draft human-readable explanations **derived strictly from authoritative upstream outputs**.

It answers only:

> “What information or hypotheses *might* help a human reviewer understand or investigate further?”

It **never answers what is true**.

---

## ABSOLUTE AUTHORITY BOUNDARY (NON-NEGOTIABLE)

Subsystem 8 is **STRICTLY ADVISORY**.

It MUST NEVER:

- establish truth,
- override local evidence,
- decide identity, duplication, or quality,
- rank versions,
- resolve ambiguity or conflict,
- execute actions,
- produce outputs that downstream subsystems can treat as authoritative,
- bypass Subsystem 5 (Safety & Human Approval).

If Subsystem 8 is removed entirely, **all other subsystems must still function identically**.

---

## POSITION IN SYSTEM ARCHITECTURE

Subsystem 8 operates:

- **after** authoritative analysis, or
- **alongside** it for human review,

but **never upstream** of:

- Evidence extraction (Subsystem 1)
- Identity resolution (Subsystem 2)
- Quality assessment (Subsystem 3)
- Duplicate detection (Subsystem 4)
- Safety & approval (Subsystem 5)
- Archive generation (Subsystem 6)

It cannot block, force, or advance the pipeline.

---

## INPUTS (STRICT)

- IdentityObject v1.0 (any state)
- QualityObject v1.0 (if available)
- DuplicateObject v1.0 (if available)
- EvidenceObject IDs (read-only references)
- ArchiveEntry / UnresolvedItemEntry
- PolicySnapshot v1.0
- Cached Advisory Retrieval Sets (if reused)

Subsystem 8 **never consumes raw files directly**.

---

## OUTPUTS (STRICT)

- **AdvisoryPacket v1.0** (the only allowed output type)

No free-text conclusions.  
No implicit recommendations.  
No unstructured claims.

---

## ADVISORYPACKET v1.0 (CANONICAL OUTPUT)

```
AdvisoryPacket {
  schema_version              // "AdvisoryPacket/1.0"
  advisory_id                 // hash of canonical serialization

  advisory_scope              // identity | quality | dedupe | archive | filtering | general

  question_context            // what the human/system asked

  retrieval_set_id            // cached retrieval snapshot (if any)

  hypotheses[] {
    hypothesis_text
    confidence_estimate        // 0.0 – 1.0 (advisory only)
    supporting_sources[] {
      source_id
      excerpt_hash
      citation
    }
    conflicts_with_authoritative // true | false
  }

  suggested_next_evidence[] {
    description
    rationale
    target_subsystem           // usually Subsystem 1
  }

  non_authoritative_disclaimer // REQUIRED, explicit

  policy_snapshot_id
  created_utc
}
```

Every AdvisoryPacket must be safe to ignore.

---

## RAG (RETRIEVAL-AUGMENTED GENERATION) RULES

### ALLOWED USES

RAG may be used for:

- descriptive catalog enrichment (cast, crew, synopsis, genres),
- advisory disambiguation support (similar titles, same-year collisions),
- listing known cuts / editions (non-binding),
- recalling prior QC decisions or user notes,
- explaining *why* the system stopped or flagged ambiguity.

### FORBIDDEN USES

RAG MUST NOT be used for:

- deciding identity,
- confirming or denying duplicates,
- ranking quality,
- resolving conflicts,
- filling evidence gaps silently.

Online information is **never authoritative**.

---

## RETRIEVAL CACHING & REPRODUCIBILITY

All RAG retrievals must be:

- cached,
- content-addressed,
- timestamped,
- reproducible.

Each retrieval set must record:
- source identifiers,
- retrieval time,
- excerpt hashes,
- relevance rationale.

If the retrieval set changes, the AdvisoryPacket must change.

---

## LoRA / FINE-TUNING (OPTIONAL, FUTURE)

### PERMITTED GOALS

LoRA or fine-tuning may be used **only** to improve:

- quality of explanations,
- consistency of report phrasing,
- robustness of subtitle/ASR tagging (for Subsystem 7 suggestions),
- recall of prior project artifacts.

### STRICT PROHIBITIONS

LoRA MUST NOT be used to:

- decide identity,
- classify duplicates,
- score quality,
- guess facts,
- replace deterministic logic.

### TRAINING DATA POLICY

- Only explicitly approved data may be used
- Training datasets must be versioned
- Model weights must be hash-pinned
- Advisory outputs must record model hash

---

## CONFLICT HANDLING (MANDATORY)

If an AdvisoryPacket hypothesis conflicts with authoritative evidence:

- `conflicts_with_authoritative = true`
- the conflict must be explicitly labeled
- advisory output must defer and stop

Advisory intelligence is **never allowed to “push through” conflict**.

---

## SAFETY & INERTNESS GUARANTEES

- AdvisoryPackets are inert by default
- No downstream subsystem may depend on them
- Subsystem 5 approval is required for *any* action influenced by advisory output
- Removing Subsystem 8 must not change system behavior

---

## AUDIT & TRACEABILITY REQUIREMENTS

Every AdvisoryPacket must record:

- referenced IdentityObject / QualityObject IDs
- retrieval_set_id (if applicable)
- policy_snapshot_id
- model hash (if ML-generated)
- explicit non-authoritative disclaimer

Humans must always be able to distinguish:
**what the system knows** vs **what it suggests**.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 8 MUST NOT:

- silently enrich data,
- silently resolve ambiguity,
- suppress conflicts,
- emit conclusions without citations,
- behave differently across runs with same inputs,
- become required for correctness.

---

## DEFINITION OF DONE (v1.0)

Subsystem 8 is locked when:

- All outputs are AdvisoryPackets
- RAG is cached and reproducible
- LoRA (if used) is boxed and auditable
- Conflicts are always deferred
- Removing the subsystem changes nothing upstream

---

# ✅ PROJECT STATUS

At this point:

- All **8 subsystems** are formally hardened
- Cross-subsystem contracts are frozen
- Conflict semantics are deterministic
- Safety and human authority are absolute
- Advisory intelligence is boxed and inert
- The system meets **forensic-grade traceability** standards
- The design is fully aligned with **AI Diagnostician–level safety and rigor**

---

## NEXT PHASE (WHEN YOU’RE READY)

The next logical phase is **implementation mapping**, not design:

- what code modules map to each subsystem,
- what schemas live where,
- what order to implement extractors,
- what minimal “walking skeleton” looks like.

If you want, the next step can be:

**“Produce an implementation roadmap aligned to this hardened spec.”**

Or, if you prefer, we can **re-audit the entire design for gaps or contradictions** before implementation.

You are now in the “build, not debate” phase.

