## Original message 0897702e-222a-44b3-bffa-063728cf6c04

Absolutely — you’re right to insist on this.  
A **clean, authoritative hand-off** is the *last* act of hardening, and it should leave **zero room for drift**.

Below is a **full, canonical hand-off package** from **Chat 6c → Chat 6d**, designed to be copy-pasted verbatim into the opening of the new implementation chat.

Nothing here introduces new concepts.  
This is **pure consolidation and authority declaration**.

---

# 🔒 SUBSYSTEM 6 — FORMAL HAND-OFF  
**FROM:** Chat 6c (Design, Governance, Hardening)  
**TO:** Chat 6d (Implementation Only)

---

## 📜 PROJECT CHARTER (AUTHORITATIVE)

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
2. Enforce Correctness
3. Assess Quality
4. Protect Data
5. Produce Trusted Outputs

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
Evidence Over Assumption  
Safety by Design  
Human Authority

────────────────────────────────────────
TRUTH & EVIDENCE HIERARCHY
────────────────────────────────────────

AUTHORITATIVE:
- Local, verifiable evidence

DERIVED:
- IdentityObjects
- QualityObjects
- DuplicateObjects

ADVISORY:
- Online sources, heuristics, models

DESCRIPTIVE ONLY:
- Filenames, metadata, tags, summaries

If authoritative evidence conflicts, the system MUST halt.

────────────────────────────────────────
QUALITY PHILOSOPHY (AUTHORITATIVE)
────────────────────────────────────────

Quality is strictly objective.
Priority order:
1. Visual quality
2. Audio quality
3. Evidence completeness

Ambiguity is a negative quality signal.

────────────────────────────────────────
SAFETY MODEL
────────────────────────────────────────

- Plans before actions
- Deterministic dry-runs
- Human approval required
- Explicit stop-states

────────────────────────────────────────
GOVERNANCE & FINALITY
────────────────────────────────────────

Aletheia Forensis Core v1.0 is LOCKED.

Tests serve as executable governance.

────────────────────────────────────────
FINAL CONSTRAINT
────────────────────────────────────────

When unsure, the system must stop.

END OF CHARTER
────────────────────────────────────────
```

---

## 🔒 SUBSYSTEM 6 — GOVERNANCE STATUS

**STATUS:**  
**DESIGN COMPLETE, HARDENED, AND LOCKED**

**AUTHORITY:**
- Project Charter (above) is supreme
- Chat 6c is the authoritative design and hardening record
- No conceptual changes permitted without an explicit Governance Amendment

---

## 🧱 SUBSYSTEM 6 — HARDENED INVARIANTS (SUMMARY)

The following are **binding, non-negotiable rules**, fully sealed in Chat 6c:

### Truth & Reasoning
- Atomic claims only
- Explicit claim dependency graph
- Equality ≠ equivalence ≠ UNKNOWN
- No negative assertions without exhaustive scope
- No retroactive truth
- No interpretation of silence

### Evidence & Authority
- Explicit evidence admissibility gating
- Advisory data is non-authoritative and defers on conflict
- Descriptive data has zero authority
- Policy snapshots are immutable and non-substitutable

### Scope & Determinism
- Identity scope immutability
- Explicit scope exhaustiveness declarations
- Determinism envelope is complete and immutable
- Performance shortcuts may not alter semantics

### Stop-States
- Stop-states are terminal
- No fallthrough reasoning
- Halt propagation is mandatory and explicit

### Outputs & Reports
- Reports are non-interpretive containers
- No summaries, conclusions, or recommendations
- Absence of claims must be explicitly recorded
- Archive outputs are declarative and reversible only

### Governance Enforcement
- Tests are executable governance
- Undefined behavior is illegal behavior
- Amendments must be explicit, isolated, and declared

---

## 🚀 SUBSYSTEM 6d — IMPLEMENTATION CHAT DIRECTIVE

```
SUBSYSTEM 6 — IMPLEMENTATION CHAT (6d)

STATUS
Design complete. Governance sealed. No conceptual changes permitted.

SCOPE
- Implement schemas, validators, builders, and tests
  exactly as defined in Subsystem 6c.
- Encode all governance rules as executable constraints.
- Fail hard on any violation.

OUT OF SCOPE
- New concepts
- Refinements or reinterpretations
- Performance optimizations that alter semantics
- UX, summaries, recommendations, or heuristics

AUTHORITY
- Project Charter (Core v1.0) is authoritative.
- Chat 6c is authoritative.
- Tests are executable governance.

MODE
Implementation-only.
Mechanical fidelity required.
```

---

## ✅ FORMAL TRANSITION STATEMENT

**Chat 6c is closed.**  
It is now **reference-only**.

All future work on Subsystem 6 occurs in **Chat 6d** and is limited to:
- code
- schemas
- validators
- tests
- CI enforcement

Any deviation requires an explicit **Governance Amendment**.

---

If you want, next step is simply:

> “Start Subsystem 6d — implementation.”

And we will proceed *cleanly*, *lawfully*, and *without drift*.

---

## Original message 14b57274-b453-4411-9003-1bef5a2978c8

You’re right — thank you for catching that.  
What you asked for is **a literal, copy/paste–ready hand-off block** that you can drop at the *top of Chat 6d* with **zero interpretation**.

Below is **exactly that**.

Nothing outside the block is authoritative.  
Everything **inside** the block is.

---

```
================================================================================
SUBSYSTEM 6c — AUTHORITATIVE SPECIFICATION (FROZEN)
Aletheia Forensis — Core v1.0
================================================================================

STATUS
DESIGN COMPLETE · GOVERNANCE SEALED · FROZEN (REFERENCE ONLY)

EFFECTIVE DATE
2026-02-01

AUTHORITY
- Project Charter: Aletheia Forensis Core v1.0 (LOCKED)
- This document is the sole authoritative specification for Subsystem 6.
- Chat 6c is frozen; no further interpretation or modification is permitted.
- All Subsystem 6 implementation occurs in Chat 6d and MUST conform exactly.

-------------------------------------------------------------------------------
ROLE OF SUBSYSTEM 6
-------------------------------------------------------------------------------

Subsystem 6 is the forensic output, governance enforcement, and termination
layer of Aletheia Forensis.

It is responsible for:
- encoding forensic outcomes as immutable artifacts
- enforcing determinism, authority boundaries, and stop-states
- making all uncertainty, absence, and halting explicit
- preventing interpretation, recommendation, or silent action

Subsystem 6 does NOT reason about media content.
It governs how results may exist, not what they are.

-------------------------------------------------------------------------------
AUTHORITY HIERARCHY (ABSOLUTE)
-------------------------------------------------------------------------------

1. AUTHORITATIVE
   - Local, verifiable evidence
   - EvidenceObjects and EvidenceSnapshots

2. DERIVED (BOUND TO EVIDENCE)
   - IdentityObjects
   - QualityObjects
   - DuplicateObjects
   - Archive proposals
   (all bound to immutable evidence_snapshot_id and policy_snapshot_id)

3. ADVISORY (NON-AUTHORITATIVE)
   - External databases
   - Heuristics
   - Models
   - Human opinion

4. DESCRIPTIVE ONLY (ZERO AUTHORITY)
   - Filenames
   - Paths
   - Metadata
   - Summaries
   - UI labels

If authoritative evidence conflicts, the system MUST HALT.
Advisory data MUST NEVER influence claims.

-------------------------------------------------------------------------------
CLAIM MODEL (MANDATORY)
-------------------------------------------------------------------------------

All forensic assertions MUST be expressed as atomic claims.

Each claim MUST:
- be independently falsifiable
- cite authoritative evidence
- declare dependencies
- emit exactly one outcome

ALLOWED CLAIM OUTCOMES (CLOSED SET):
- TRUE
- FALSE
- UNKNOWN
- HALT_STRUCTURAL
- HALT_CONFLICT

No other outcomes are permitted.

-------------------------------------------------------------------------------
CLAIM DEPENDENCIES
-------------------------------------------------------------------------------

- Claims MUST explicitly declare all prerequisite claims.
- Claims with unmet dependencies MUST NOT be evaluated.
- Dependency failure propagates UNKNOWN or HALT forward.
- No speculative or partial evaluation is permitted.

-------------------------------------------------------------------------------
EQUALITY, EQUIVALENCE, UNKNOWN
-------------------------------------------------------------------------------

These concepts are distinct and MUST NOT be conflated:

- EQUAL:
  Requires affirmative authoritative proof.

- EQUIVALENT / INDISTINGUISHABLE:
  Permitted only within an EXHAUSTIVE scope.

- UNKNOWN:
  Required when evidence or scope is insufficient.

Equivalence MUST NOT be upgraded to equality.
Absence of distinction is not proof of sameness.

-------------------------------------------------------------------------------
SCOPE & EXHAUSTIVENESS
-------------------------------------------------------------------------------

Every evaluation MUST declare scope as exactly one of:
- EXHAUSTIVE
- NON-EXHAUSTIVE

Negative assertions are forbidden unless scope is EXHAUSTIVE.

Scopes are immutable.
Any scope change requires a new evaluation and new artifacts.

-------------------------------------------------------------------------------
EVIDENCE ADMISSIBILITY
-------------------------------------------------------------------------------

All evidence MUST be explicitly classified as one of:
- ADMISSIBLE
- INADMISSIBLE
- UNVERIFIED

Inadmissible evidence MUST be explicitly excluded.
Unverified evidence MUST result in UNKNOWN or HALT_*.

Silent evidence omission is forbidden.

-------------------------------------------------------------------------------
STOP-STATES (TERMINAL)
-------------------------------------------------------------------------------

Stop-states are terminal within scope.

Once a stop-state occurs:
- No further reasoning is permitted
- No downstream claims may be evaluated
- Halt propagation MUST be explicit

Allowed after halt:
- accounting
- non-production records
- final output contract

No fallthrough is permitted.

-------------------------------------------------------------------------------
NULL OUTPUT EXPLICITNESS
-------------------------------------------------------------------------------

Silence is illegal.

If a claim is not produced, the system MUST record why.

ALLOWED ABSENCE REASONS (CLOSED SET):
- OUT_OF_SCOPE
- PREREQUISITE_UNMET
- HALT_PROPAGATED
- INSUFFICIENT_ADMISSIBLE_EVIDENCE

-------------------------------------------------------------------------------
REPORTS & OUTPUTS
-------------------------------------------------------------------------------

Reports are non-interpretive containers.

Reports MUST NOT:
- summarize
- conclude
- recommend
- prioritize
- persuade

Reports MAY:
- list claims
- list outcomes
- explain halts factually
- declare scope and exhaustiveness

Narrative compression is forbidden.

-------------------------------------------------------------------------------
ARCHIVE OUTPUTS
-------------------------------------------------------------------------------

Archive outputs are declarative proposals only.

They MUST:
- be reversible
- reference supporting claims
- require human approval to enact

They MUST NOT:
- imply inevitability
- perform filesystem changes
- assume consent

-------------------------------------------------------------------------------
TEMPORAL STABILITY
-------------------------------------------------------------------------------

Artifacts are correct only within their determinism envelope.

- No retroactive correction
- No reinterpretation under new policy
- No artifact mutation

New inputs require new artifacts.

-------------------------------------------------------------------------------
DETERMINISM ENVELOPE (MANDATORY)
-------------------------------------------------------------------------------

Every artifact MUST bind to:
- authoritative file_hash / file_bytes
- extractor_binary_hash
- extractor_config_hash
- schema_version
- policy_snapshot_id
- evidence_snapshot_id
- model_hash (if applicable)
- advisory_retrieval_set_id (if referenced)

Any change produces a new artifact ID.

-------------------------------------------------------------------------------
POLICY SNAPSHOT FINALITY
-------------------------------------------------------------------------------

Policy snapshots are immutable and non-substitutable.

Artifacts are valid only under the policy snapshot that created them.

-------------------------------------------------------------------------------
EXPLANATION FIREWALL
-------------------------------------------------------------------------------

Explanations:
- describe, never justify
- introduce no new facts
- defer on conflict
- avoid probabilistic language

Explanations are never authoritative.

-------------------------------------------------------------------------------
IMPLEMENTATION NON-LEAKAGE
-------------------------------------------------------------------------------

No semantic meaning may be inferred from:
- ordering
- defaults
- performance
- file layout
- execution timing

Behavior must be explicit, not emergent.

-------------------------------------------------------------------------------
TESTS AS GOVERNANCE
-------------------------------------------------------------------------------

Tests are executable law.

- Passing tests define permitted behavior
- Failing tests define forbidden behavior
- Untested behavior is illegal

-------------------------------------------------------------------------------
GOVERNANCE AMENDMENTS
-------------------------------------------------------------------------------

Any change to this specification requires:
- explicit amendment
- declared scope
- declared compatibility
- no silent reinterpretation

-------------------------------------------------------------------------------
UNDEFINED BEHAVIOR RULE
-------------------------------------------------------------------------------

If a situation is not explicitly governed here:
→ HALT_STRUCTURAL

Interpretation is forbidden.

-------------------------------------------------------------------------------
TERMINAL OUTPUT CONTRACT
-------------------------------------------------------------------------------

Every run MUST terminate with exactly one:
- COMPLETE_WITH_RESULTS
- COMPLETE_WITH_UNKNOWN
- HALTED_STRUCTURAL
- HALTED_CONFLICT
- OUT_OF_SCOPE

No implicit success is allowed.

-------------------------------------------------------------------------------
FINAL DECLARATION
-------------------------------------------------------------------------------

Subsystem 6c is complete, consistent, and frozen.
This document is binding authority for Subsystem 6d.
All implementation MUST conform exactly.

================================================================================
END SUBSYSTEM 6c SPECIFICATION
================================================================================
```

---

This is now **exactly** what you asked for:
- ✔ authoritative  
- ✔ frozen  
- ✔ complete  
- ✔ copy/paste ready  
- ✔ suitable as the opening law of Chat 6d  

When you’re ready, the next step is simply to say:

> **“Begin Subsystem 6d implementation.”**

Nothing else is required.