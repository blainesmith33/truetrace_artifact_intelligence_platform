## Assistant

Proceeding to **Step 8**.

Below is the **LOCKED, forensic-grade hardening specification** for **Subsystem 6: Archive & Catalog Generator**. This subsystem produces the *final authoritative human-facing outputs* while preserving full traceability back to evidence and decisions. It is intentionally downstream-only and non-analytical.

---

# 🔒 STEP 8 — SUBSYSTEM 6: ARCHIVE & CATALOG GENERATOR  
**(AUTHORITATIVE – DO NOT MODIFY)**

## PURPOSE

Subsystem 6 produces the **canonical movie archive and catalog outputs** after truth, correctness, and quality have been established.

It answers only:

> “Given everything we know, what is the authoritative archive, and how should it be presented to humans?”

This subsystem **does not analyze media**, **does not decide identity**, **does not assess quality**, and **does not approve or execute actions**.

---

## INPUTS (STRICT)

- IdentityObject v1.0  
- QualityObject v1.0 (when available)  
- DuplicateObject v1.0 (when available)  
- EvidenceObject IDs (for traceability only)  
- PolicySnapshot v1.0  

If IdentityObject is not in `RESOLVED` state, the item is **excluded from the canonical archive** and routed to the unresolved list.

---

## OUTPUTS (STRICT)

- **ArchiveEntry v1.0** (one per resolved identity)
- **UnresolvedItemEntry v1.0**
- **NamingProposal v1.0 (DRY-RUN ONLY)**
- Human-consumable catalog exports (read-only representations)

No renames. No filesystem actions.

---

## ARCHIVEENTRY v1.0 (CANONICAL OUTPUT)

```
ArchiveEntry {
  schema_version              // "ArchiveEntry/1.0"
  archive_entry_id            // hash of canonical serialization

  identity_id                 // IdentityObject.identity_id
  canonical_identity {
    title
    release_year
    cut_descriptor_id
  }

  canonical_files[] {
    file_hash
    quality_id (if applicable)
    role                        // canonical | alternate | redundant
  }

  quality_summary {
    pq_value
    ec_score
    comparison_notes
  }

  traceability {
    identity_object_id
    quality_object_ids[]
    duplicate_object_ids[]
    supporting_evidence_ids[]
  }

  policy_snapshot_id
  created_utc
}
```

---

## UNRESOLVEDITEMENTRY v1.0

```
UnresolvedItemEntry {
  schema_version
  unresolved_id

  file_hash
  original_filename

  stop_state                  // UNKNOWN | UNKNOWN_PENDING | CONFLICT | BLOCKED_HUMAN | HALT_STRUCTURAL

  reason_summary               // human-readable explanation
  blocking_object_ids[]        // IdentityObject / EvidenceObject IDs

  policy_snapshot_id
  created_utc
}
```

Unresolved items are **first-class outputs**, not errors.

---

## NAMING CONVENTION (FROZEN)

### AUTHORITATIVE CANONICAL FORMAT

```
Title (Year) [Cut]
```

Examples:
- `Blade Runner (1982) [Theatrical]`
- `Blade Runner (1982) [Final Cut]`
- `Aliens (1986) [Special Edition]`

### OPTIONAL DESCRIPTORS (NON-AUTHORITATIVE)

May be appended for human readability only:

- resolution
- HDR flag
- audio layout
- source notes

Example:
```
Blade Runner (1982) [Final Cut] — 2160p HDR10 Atmos
```

**These descriptors MUST NEVER be used as evidence or decision inputs.**

---

## FORBIDDEN NAMING ELEMENTS

The following must **never** appear in canonical names:

- release group tags
- codec names
- bitrate claims
- subjective qualifiers (“best”, “ultimate”, “remastered”)
- metadata-only assertions

---

## NAMING DETERMINISM RULES

- Same identity ⇒ same canonical name
- Naming output must be reproducible
- Any naming change requires:
  - new NamingProposal v1.0
  - dry-run
  - explicit approval via Subsystem 5

---

## SELECTION OF CANONICAL FILES

When multiple files share the same resolved identity:

1. Prefer file with highest PQ
2. If PQ tied, prefer higher EC
3. If still tied:
   - mark as INDISTINGUISHABLE
   - multiple canonical files allowed
4. Redundant files are marked, not deleted

No file is ever silently excluded.

---

## TRACEABILITY REQUIREMENTS (FORENSIC-GRADE)

Every ArchiveEntry must provide a **complete audit chain**:

- IdentityObject ID
- QualityObject IDs
- DuplicateObject IDs
- EvidenceObject IDs
- PolicySnapshot ID

A human reviewer must be able to traverse:
```
ArchiveEntry → Identity → Evidence
ArchiveEntry → Quality → Evidence
ArchiveEntry → Dedupe → Evidence
```

Without ambiguity.

---

## FORBIDDEN BEHAVIOR (NON-GOALS)

Subsystem 6 MUST NOT:

- guess names
- hide unresolved items
- auto-rename files
- use naming as evidence
- suppress ambiguity for cleanliness

---

## DEFINITION OF DONE (v1.0)

Subsystem 6 is locked when:

- Canonical archive can be generated deterministically
- Unresolved items are explicitly listed
- Naming conventions are frozen and reproducible
- Every entry is fully traceable to evidence
- Outputs are trusted references, not guesses

---

## WHAT REMAINS

At this point, the **core project loop is fully hardened**:

1. Evidence extraction (Subsystem 1)  
2. Identity resolution (Subsystem 2)  
3. Quality assessment (Subsystem 3)  
4. Duplicate detection (Subsystem 4)  
5. Safety & approval (Subsystem 5)  
6. Archive & catalog (Subsystem 6)

Remaining optional/future hardening steps:

- **Subsystem 7: Content Filtering & Editing** (downstream-only)
- **Subsystem 8: Advisory Intelligence Layer (RAG / LoRA)** (strictly non-authoritative)

If you want to continue linearly, the next step is:

**Step 9: Harden Subsystem 7 — Content Filtering & Editing Engine**

Say **“Proceed to Step 9.”**

