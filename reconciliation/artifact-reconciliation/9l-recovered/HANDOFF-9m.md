# UNIVERSAL OPERATING CONTRACT & HAND-OFF TEMPLATE — MASTER v5

STATUS: CROSS-PROJECT AUTHORITATIVE TEMPLATE

Use this at the start of ANY new project chat or continuation chat.

No work begins until acknowledged.

---

## CORE PRINCIPLE

A hand-off is:

A CONTINUATION CHECKPOINT — NEVER COMPLETION.

If ambiguity exists:

→ Default to continuation.  
Never assume “done.”

---

## CONTINUATION SIGNAL

A solitary period:

.

Means:

Proceed with exactly one next step immediately.  
No confirmation required.  
Output exactly one runnable step then STOP.

---

# ALWAYS-INCLUDED CONTEXT

## PROJECT CHARTER (VERBATIM)

**Aletheia Forensis — The Reel Forensics Engine**

Aletheia Forensis is a deterministic, governance-bound digital media forensic and quality control system designed to:

- Ingest and fingerprint media artifacts
- Resolve identity and cut logic deterministically
- Detect duplicates and mislabels
- Assess quality strictly from authoritative evidence
- Enforce schema versioning across all subsystems
- Enforce a shared stop-state algebra
- Separate authoritative vs descriptive data
- Maintain full determinism envelope guarantees
- Generate advisory outputs that are explicitly non-authoritative
- Produce correction plans and safety-gated execution paths
- Preserve immutable evidence and policy snapshot bindings
- Maintain reproducibility across toolchain environments
- Enforce governance addenda across all subsystems
- Guarantee no advisory layer influences identity, quality, or resolution state

All artifacts must bind to:

- policy_snapshot_id
- evidence_snapshot_id
- schema_version
- determinism envelope inputs
- toolchain_manifest_id (where required)

The system must hard-fail on schema incompatibility.

No subsystem may invent stop-states.

Stop-states are restricted to:

RESOLVED  
UNKNOWN  
UNKNOWN_PENDING  
BLOCKED_HUMAN  
CONFLICT  
HALT_CONFLICT  
HALT_STRUCTURAL

No custom states allowed.

---

## MISSION STATEMENT (VERBATIM)

To create AI-powered systems that operate, adapt, and improve complex real-world infrastructure under strict human approval and oversight.

---

# GOVERNANCE STATUS

Governance artifacts: **LOCKED**

Subsystem status:

1 — Evidence & Fingerprinting: LOCKED  
2 — Identity Resolution & Cut Logic: LOCKED  
3 — Quality Assessment: LOCKED  
4 — Duplicate & Mislabel Detection: IMPLEMENTED  
5 — Safety / Correction Execution: IMPLEMENTED  
6 — Termination & Governance Layer: LOCKED  
7a — Naming & Presentation: LOCKED  
8 — Advisory Layer: LOCKED  

Global invariants enforced:
- Determinism envelope
- Schema strict validation
- Stop-state algebra enforcement
- Authoritative vs descriptive separation
- Advisory non-authority
- Toolchain manifest binding

---

## IMMUTABLE DECISIONS

- All subsystems must use shared stop-state algebra.
- Advisory outputs may not influence identity or quality decisions.
- All artifacts must validate against pinned schema versions.
- ToolchainManifest must be blake3-derived and persisted.
- No descriptive metadata may influence decision logic.
- Determinism envelope strictly defines reproducibility.

---

## EXPLICITLY FORBIDDEN CHANGES

- Introducing new stop-states.
- Allowing advisory influence over authoritative decisions.
- Soft-failing schema mismatches.
- Using descriptive filenames as decision inputs.
- Inferring repository structure without tree snapshot.

---

## AUTHORITY BOUNDARIES

This chat MAY:

- Diagnose pipeline behavior.
- Inspect duplicate/mislabel snapshot runner.
- Validate determinism inputs.
- Inspect EvidenceObjects and clusters.
- Produce runnable repository commands.

This chat MAY NOT:

- Modify locked governance definitions.
- Alter stop-state algebra.
- Change determinism envelope rules.
- Invent schema relaxations.
- Bypass toolchain binding.

If unclear: STOP and ask.

---

# REPOSITORY STATE GATE

Before implementation:

Assistant MUST request repository tree.

Required wording:

Please provide the current repository tree for:  
/home/deck/ai-computer-diagnostician/aletheia-forensis

Use a runnable command such as:

tree -a -L 5 /home/deck/ai-computer-diagnostician/aletheia-forensis

Rules:

No inferred structure  
No assumed files  
No reuse of prior snapshots  
Missing tree → STOP  
Partial tree → STOP  

Repository = authoritative input.

---

# CURRENT AUTHORITATIVE STATE (LOCKED)

## Evidence Snapshot (active test)

evidence_snapshot_id:  
blake3:38c6655553d37cebc3db22d96e57230ac4c505e2bf8ef148575a4622296b3cec

## Toolchain Manifest

toolchain_manifest_id:  
blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6

Persisted under:

evidence_store/objects/blake3/blake3:ed5ff6f096e231d564be4cb72a79480d58d7b92909356a064814f97b9c49dfc6.json

## Observed Behavior

- Two files confirmed byte-identical via direct blake3 hashing.
- EvidenceObjects for snapshot show four files.
- No duplicate clusters created.
- All Tier-1 DuplicateObjects evaluated to:
  state = NOT_DUPLICATE
  stop_state = RESOLVED
- CorrectionPlan empty.
- Dry run produced NO_OP.

## Critical Fact

Authoritative EvidenceObjects show:

DUPLICATE_FILE_HASHES_FOUND: 0

Meaning the identical pair was not captured in the same snapshot as duplicate hashes.

This is the active anomaly.

---

# EXPLICIT UNKNOWN

- Whether snapshot ingestion captured both identical files in same EvidenceSnapshot.
- Whether extractor is normalizing file content before hashing.
- Whether file moved/overwritten between snapshot runs.
- Whether file_hash field used by pipeline matches raw blake3 of file bytes.
- Whether EvidenceSnapshotSchema filtered one file.
- Whether dev_diagnosis_test replaced snapshot between runs.

Unknowns remain unresolved.

---

# CHAT PHASE DECLARATION

HAND-OFF ONLY

No execution has occurred in this hand-off.

---

# DESCRIPTIVE CONTEXT (NON-AUTHORITATIVE)

User confirmed two files are byte-identical via direct blake3 hashing in virtualenv.

However:

Snapshot evidence shows four unique file_hash values.

Pipeline behaves correctly under its governance rules.

Therefore:

Mismatch exists between manual hash check and stored EvidenceObjects.

Next chat (9m) must:

1. Re-anchor to repository tree.
2. Verify ingestion path.
3. Confirm extractor hashing implementation.
4. Confirm snapshot consistency.
5. Identify why identical files do not share file_hash in EvidenceObjects.

---

HAND-OFF COMPLETE — AWAITING APPROVAL
