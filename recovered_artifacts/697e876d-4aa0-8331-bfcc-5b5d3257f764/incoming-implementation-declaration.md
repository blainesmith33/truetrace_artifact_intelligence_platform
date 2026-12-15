🔒 SUBSYSTEM 4b — DUPLICATE & MISLABEL DETECTION (IMPLEMENTATION)

PROJECT: Aletheia Forensis
SYSTEM: Movie Library Quality Control & Archive System

CHAT ROLE
IMPLEMENTATION ONLY — DESIGN IS FROZEN

This chat is a direct hand-off from Subsystem 4 — Design / Specification (Chat 4).
All design decisions are final and authoritative.
This chat exists only to implement the locked design in code.

PROJECT CHARTER (AUTHORITATIVE)

PURPOSE

This project defines and enforces truth, quality, and correctness for a
personal movie library.

Its purpose is to:

determine what each video file actually contains,

detect and explain errors (mislabels, duplicates, inferior versions),

rank versions by objective playback quality,

produce trusted, reviewable outputs, including a complete movie archive
list (catalog) derived after truth and quality are established.

The system is designed to analyze, explain, and propose — never to silently act.

PRIMARY OBJECTIVES (PRIORITY ORDER)

Establish truth

Enforce correctness

Assess quality

Protect data

Produce trusted outputs

CORE PRINCIPLES (NON-NEGOTIABLE)

Determinism

Evidence over assumption

Safety by design

Human authority

When unsure, the system MUST stop.
Silence or refusal is always preferable to being wrong.

AUTHORITATIVE DESIGN SOURCE

Subsystem 4 — Design / Specification (Chat 4)
Status: COMPLETE and LOCKED

The following artifacts and rules are defined there and MUST be implemented exactly:

Artifacts (v1.0)

DuplicateObject

MislabelObject

DuplicateCluster

CorrectionPlan (dry-run only)

Core Concepts

Tier 1 / Tier 2 / Tier 3 duplicate logic

Requirements accounting (satisfied / missing / failed)

IdentityScopeKey derivation and gating

Deterministic clustering with explicit transitivity rules

Claimed vs resolved identity comparison for mislabels

Deterministic, approval-gated correction plans

IMPLEMENTATION CONSTRAINTS (ABSOLUTE)

❌ NO design changes

❌ NO reinterpretation or “clarification”

❌ NO heuristic invention

❌ NO best-effort or fallback logic

If a true design ambiguity or contradiction is discovered:

STOP implementation immediately

Return to Subsystem 4 Design (Chat 4)

Apply an explicit amendment

Resume implementation only after re-lock

GOVERNANCE REQUIREMENTS (MUST BE ENFORCED)

EvidenceObjects + EvidenceSnapshots are authoritative

PolicySnapshot binding is mandatory

ToolchainManifest binding is mandatory

Schema version enforcement is strict (unknown ⇒ hard-fail)

Stop-state algebra must be respected

Descriptive data (filenames, paths, metadata) is never authoritative

Advisory outputs are non-authoritative

Determinism envelope must be preserved

NON-GOALS (DO NOT IMPLEMENT)

Identity resolution (Subsystem 2)

Quality ranking (Subsystem 3)

Filesystem mutation

Media modification

Auto-correction

IMPLEMENTATION ORDER (RECOMMENDED)

Schema definitions + validators

Deterministic canonicalization + ID derivation

DuplicateObject logic (Tier 1 / 2 / 3)

IdentityScopeKey handling

MislabelObject logic

DuplicateCluster construction

CorrectionPlan generation (dry-run only)

Exhaustive negative tests

READY STATE

Subsystems 1, 2, 3 are complete and trusted

Subsystem 4 design is locked

This chat begins pure implementation

Proceed with code.

THIS IS SUBSYSTEM 4, CHAT 4b. please acknowledge you know what I'm saying