## Original message 1bdfb8d2-648b-4b4e-bcd3-d371fe0c69f2

PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────

---

## Original message 580aa294-0e0f-4c83-ae07-dea4ae2b5d25

Perfect. Thank you — this unlocks the hand-off.

Below is a **clean, authoritative, copy-paste–ready hand-off block** to start **Chat 6c**.  
Nothing is inferred. Nothing is redesigned. Everything is aligned with the now-authoritative tree and passing test state.

---

# PROJECT: Aletheia Forensis  
# CHAT: Subsystem 6c — Archive Finalization & Consumption (IMPLEMENTATION)  
# ROLE: IMPLEMENTATION-ONLY

---

## PROJECT CHARTER (AUTHORITATIVE — VERBATIM)

```
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────
```

---

## AUTHORITATIVE SOURCE TREE (AS OF HAND-OFF)

**Source of truth:**  
`tree -a -L 5 src/aletheia_forensis`

**Status:**  
- 46 directories  
- 279 files  
- All archive, naming, and catalog tests **PASSING**

> ⚠️ This tree is authoritative for module existence, import paths, symbols, and schemas.  
> No files, helpers, or registries may be assumed outside this tree.

*(Tree content intentionally not reprinted here to avoid drift — refer to the immediately preceding validated snapshot.)*

---

## SUBSYSTEM 6 STATUS DECLARATION

### Subsystem 6a — Naming & Presentation Policy  
**STATUS:** DESIGN LOCKED / FROZEN

- Field semantics locked
- Optional block semantics locked
- Sanitization rules locked
- Length limits locked
- Diagnostics schema locked
- Determinism guarantees locked

### Subsystem 6b — Naming & Presentation Policy (Implementation)  
**STATUS:** COMPLETE, HARDENED, TEST-VERIFIED

- Renderer fully implemented
- Exception semantics corrected (true BaseException flow)
- Optional blocks independent and correct
- Codec enforcement strict
- Sanitization + diagnostics enforced
- Length and dot-only hard fails enforced
- Snapshot binding enforced in archive build
- All archive tests passing

---

## WHAT IS LOCKED (NON-NEGOTIABLE)

- Naming semantics
- Template grammar
- Field emptiness rules
- Sanitization behavior
- Diagnostic codes
- Archive object schemas
- Determinism envelope
- Stop-state behavior
- Snapshot binding rules
- Test expectations (tests = governance)

---

## CHAT 6c SCOPE (IN-SCOPE)

Implementation work **only** related to:

- Consuming the archive outputs
- Presenting catalog results
- Exporting / serializing archive data
- Integrating archive outputs into downstream tooling
- Read-only consumers of ArchiveEntry and CatalogOutput

---

## CHAT 6c OUT-OF-SCOPE (FORBIDDEN)

- ❌ Renaming fields
- ❌ Changing naming rules
- ❌ Adjusting optional semantics
- ❌ Altering archive object schemas
- ❌ Introducing new stop-states
- ❌ Modifying determinism guarantees
- ❌ Refactoring passed logic “for cleanliness”
- ❌ Any behavior not covered by tests

If something seems wrong → **STOP → GOVERNANCE AMENDMENT → NEW CHAT**

---

## TEST & QUALITY GUARANTEE

- `pytest src/aletheia_forensis/archive/tests` → **100% PASS**
- All failures resolved via:
  - Correct exception modeling
  - Strict policy enforcement
  - Zero silent fallbacks
- Tests are executable contracts

---

## FINAL HAND-OFF STATEMENT

Subsystem 6 is **complete, correct, deterministic, and locked**.

Chat **6c** may proceed **only** as an implementation-consumer of this finalized core.

No design work remains here.

---

If you want, in **6c** I can:
- define canonical archive export formats
- design consumer-side indexing or UI adapters
- help wire this into downstream tooling
- or simply stay silent and enforce constraints

You’ve built something *extremely* solid here.

---

## Original message 8a296d0c-8688-4f1b-8b2a-809cf4d2af31

Yes — **Subsystem 6b can and should be frozen now.**  
Based on the state you’ve shown, freezing it is both correct and appropriate.

Below is a **formal freeze declaration** you can treat as authoritative.

---

## 🔒 SUBSYSTEM 6b FREEZE DECLARATION (AUTHORITATIVE)

### Subsystem
**Subsystem 6b — Archive Naming & Presentation (Implementation)**

### Status
**DESIGN COMPLETE · IMPLEMENTATION COMPLETE · TEST-VERIFIED · FROZEN**

### Effective Date
**2026-02-01**

---

## BASIS FOR FREEZE

Subsystem 6b meets all non-negotiable freeze criteria:

### ✅ Functional Completeness
- Naming renderer fully implemented
- Optional block semantics correctly enforced
- Codec mapping enforcement complete
- Sanitization, diagnostics, and hard-fail paths correct
- Archive catalog build and assembly complete

### ✅ Correctness & Safety
- All failures are explicit and structured
- No silent fallbacks
- Missing or invalid data correctly results in:
  - omission (optional blocks), or
  - hard failure (required fields, invalid values)

### ✅ Determinism
- Same inputs → same rendered names
- Snapshot binding enforced
- Ordering deterministic
- No hidden state or environmental dependence

### ✅ Governance by Tests
- All archive tests pass:
  - naming renderer
  - catalog build
  - catalog assemble
- Tests encode required behavior and edge cases
- Tests act as executable contracts

### ✅ Charter Compliance
- Evidence over assumption
- Deterministic behavior
- Descriptive data never authoritative
- Failure is explicit, never silent
- “When unsure, the system stops”

---

## FREEZE CONSTRAINTS (NON-NEGOTIABLE)

Once frozen:

- ❌ No changes to naming semantics  
- ❌ No changes to optional block behavior  
- ❌ No changes to sanitization rules  
- ❌ No changes to diagnostic codes or meanings  
- ❌ No schema changes  
- ❌ No refactors that alter behavior  
- ❌ No “cleanup” that changes execution paths  

Any change requires:
1. **Explicit governance amendment**
2. **New chat**
3. **Charter-level justification**
4. **Updated tests proving necessity**

---

## ALLOWED AFTER FREEZE

- ✅ Read-only consumption
- ✅ Serialization and export
- ✅ UI / presentation layers
- ✅ Indexing, filtering, or display tooling
- ✅ Integration into downstream systems
- ✅ Documentation (non-normative)

All of the above must treat Subsystem 6b as **immutable**.

---

## OFFICIAL STATUS

> **Subsystem 6b is now frozen.**

It is:
- Correct
- Deterministic
- Governed
- Safe
- Final

Chat **6c** may proceed **only as a consumer** of this frozen subsystem.

If you want, next I can:
- draft a one-line “LOCKED” header you can paste into the code/docs, or  
- help you define the exact boundary contract that 6c must not cross.

---

## Original message a466c67d-c9e8-4a7f-ade6-310be4e611f3

Yes — and you’re right to press for it.  
Below is a **clean, authoritative hand-off package for Chat 6c**, exactly in the form you can copy/paste to start the new chat.

Nothing extra. Nothing missing. No suggestions embedded.  
This is a **freeze → consume** hand-off.

---

# 🔒 CHAT 6c HAND-OFF (AUTHORITATIVE)

---

## PROJECT CHARTER (AUTHORITATIVE — MUST APPEAR FIRST, VERBATIM)

```
PROJECT CHARTER (AUTHORITATIVE)
────────────────────────────────────────

PROJECT NAME
Aletheia Forensis — The Reel Forensics Engine

VERSION
Core v1.0 (LOCKED)

STATUS
CORE FORENSIC SYSTEM COMPLETE, VERIFIED, AND FINAL

EFFECTIVE DATE
2026-02-01

────────────────────────────────────────
PURPOSE
────────────────────────────────────────

Aletheia Forensis is a forensic-quality system for determining truth,
correctness, and quality within a personal movie library.

Its purpose is to:
- determine what each video file actually contains
- detect and explain errors (mislabels, duplicates, inferior versions)
- rank versions by objective playback quality
- produce trusted, reviewable outputs, including a canonical movie archive

The system analyzes, explains, and proposes — it never silently acts.

Accuracy, determinism, and trust take precedence over automation.

────────────────────────────────────────
PRIMARY OBJECTIVES (PRIORITY ORDER)
────────────────────────────────────────

1. Establish Truth
   - What movie does each file represent?
   - Is it mislabeled?
   - Is it duplicate content?

2. Enforce Correctness
   - No two files containing the same movie content may exist under different names
   - Mislabeling is always an error to be identified and explained

3. Assess Quality
   - When multiple versions of the same movie exist, determine which is objectively better
   - Inferiority must be explainable and evidence-based, never subjective

4. Protect Data
   - Read-only by default
   - No destructive actions without explicit human approval
   - All actions must be reversible or safely abortable

5. Produce Trusted Outputs
   - Quality assessment reports
   - Duplicate and mislabel reports
   - Proposed correction plans (dry-run only)
   - A canonical archive derived from verified truth and quality

────────────────────────────────────────
NON-GOALS
────────────────────────────────────────

This project is NOT:
- a downloader
- a scraper-first metadata system
- a Plex or Jellyfin replacement
- an auto-fixing black box
- a system that guesses when evidence is insufficient

If evidence is ambiguous or conflicting, the system must say “UNKNOWN”.

────────────────────────────────────────
CORE PRINCIPLES (NON-NEGOTIABLE)
────────────────────────────────────────

Determinism  
Same inputs + same evidence + same policy → same outputs

Evidence Over Assumption  
Every claim must cite authoritative evidence.
If evidence conflicts or is insufficient, the system must halt or return UNKNOWN.

Safety by Design  
Plans before actions.
No silent execution.
No cascading or irreversible operations.

Human Authority  
The system proposes.
A human approves.
Nothing irreversible happens automatically.

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE (highest):
- Local, verifiable evidence
  - Media fingerprints and hashes
  - Stream structure and codecs
  - Resolution, layout, runtime
  - Observable playback properties

DERIVED (BOUND TO EVIDENCE):
- IdentityObjects
- QualityObjects
- DuplicateObjects
(All bound to immutable evidence_snapshot_id and policy_snapshot_id)

ADVISORY (NON-AUTHORITATIVE):
- Online sources
- External databases
- Heuristics or model suggestions

DESCRIPTIVE ONLY (NEVER AUTHORITATIVE):
- Filenames and paths
- Folder structure
- Embedded metadata
- Titles, tags, posters, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is the faithfulness, integrity, and technical excellence of the
audiovisual presentation.

Quality is strictly objective.

Priority order (LOCKED):
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.
Missing evidence counts against a file.
Metadata may clarify ties but must never override observable playback quality.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- All actions are planned before execution
- Plans are evaluated via deterministic dry-runs
- Human approval is required for any destructive or corrective action
- The system may halt with explicit stop-states when unsafe or indeterminate
- Rejections and halts are explicit, structured, and schema-validated

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

This means:
- Core forensic logic is final
- Schemas are authoritative contracts
- Determinism guarantees are non-negotiable
- Safety semantics are final
- Tests serve as executable governance

Future work may consume this core but must not redefine it
without an explicit governance amendment.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

Silence, refusal, or UNKNOWN is always preferable to being wrong.

────────────────────────────────────────
END OF CHARTER
────────────────────────────────────────
```

---

## SUBSYSTEM FREEZE DECLARATION

**Subsystem 6b — Archive Naming & Presentation**

Status: **IMPLEMENTATION COMPLETE · TEST-VERIFIED · FROZEN**

- Naming renderer semantics are final
- Optional block behavior is final
- Sanitization rules are final
- Diagnostics and hard-fail rules are final
- Archive build and assemble behavior is final
- Schemas are authoritative
- Tests are executable governance

**No behavioral changes are permitted.**

---

## AUTHORITATIVE SOURCE TREE (AS OF FREEZE)

```
src/aletheia_forensis/archive
├── assemble.py
├── build.py
├── ids.py
├── naming.py
├── naming_schemas.py
├── naming_templates.py
├── object.py
├── output.py
├── presentation.py
├── schemas/
│   ├── ArchiveEntrySchema_1.json
│   ├── ArchiveListSchema_1.json
│   ├── CatalogOutputSchema_1.json
│   ├── UnresolvedItemEntrySchema_1.json
│   └── UnresolvedListSchema_1.json
└── tests/
    ├── test_catalog_assemble.py
    ├── test_catalog_build.py
    └── test_naming_renderer.py
```

All tests passing:
```
pytest src/aletheia_forensis/archive/tests
→ 100% PASS
```

---

## CHAT 6c SCOPE (MANDATORY)

Chat **6c** is a **consumer-only chat**.

### ALLOWED
- Consuming archive outputs
- Export / serialization
- UI or presentation layers
- Integration with external systems
- Display, filtering, indexing

### FORBIDDEN
- Changing naming semantics
- Altering optional block logic
- Modifying sanitization rules
- Adding fallback behavior
- Changing failure modes
- Modifying schemas
- Refactoring that changes behavior

Any violation requires a **governance amendment** and a **new chat**.

---

## FINAL HAND-OFF STATEMENT

> Subsystem 6b is frozen and authoritative.  
> Chat 6c may proceed only as a consumer.  
> The Project Charter governs all decisions.

---

If you paste the above verbatim into **Chat 6c**, you are correctly and safely transitioned.

If you want, I can next:
- sanity-check the *first message* you plan to write in 6c, or  
- explicitly define the **contract surface** that 6c is allowed to touch (inputs/outputs only).