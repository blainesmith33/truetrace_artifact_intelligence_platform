SUBSYSTEM 4b — Duplicate & Mislabel Detection (Implementation)

PROJECT: Aletheia Forensis
SUBSYSTEM: Subsystem 4 — Duplicate & Mislabel Detection
CHAT ROLE: IMPLEMENTATION ONLY
DESIGN SOURCE: Subsystem 4 — Design / Specification (Chat 4, FROZEN)

────────────────────────────────────────
AUTHORITATIVE CONTEXT (MANDATORY)
────────────────────────────────────────

• Project Charter (LOCKED, authoritative)
• Global Governance Addenda (LOCKED):
  - Evidence Snapshot Binding
  - No Raw Logs as Authority
  - Schema Compatibility & Version Enforcement
  - Stop-State Algebra
  - Advisory Non-Authority
  - Determinism Envelope & Reproducibility
  - Authoritative vs Descriptive Data
  - Toolchain Manifest Requirement
• Subsystem 4 Design / Specification (Chat 4, frozen)

No design changes are permitted in this chat.

────────────────────────────────────────
IMPLEMENTATION ESCALATION RULE
────────────────────────────────────────

If implementation reveals:
- a design defect
- an ambiguity
- a missing requirement

THEN:
1) STOP implementation immediately
2) Return to Subsystem 4 design chat
3) Apply an explicit design amendment
4) Re-lock design
5) Resume implementation here

No exceptions.

────────────────────────────────────────
IMPLEMENTATION SCOPE (EXACT)
────────────────────────────────────────

Implement the following artifacts EXACTLY as specified in Subsystem 4 design:

1) DuplicateObject v1.0
   - Tier 1 / Tier 2 / Tier 3 duplicate classification
   - Requirements accounting (satisfied / missing / failed)
   - Evidence snapshot + policy snapshot binding
   - Stop-state enforcement
   - Deterministic IDs

2) MislabelObject v1.0
   - Claimed vs resolved identity comparison
   - UNKNOWN as first-class outcome
   - Filenames / paths treated as descriptive only
   - Evidence snapshot binding

3) IdentityScopeKey
   - Derived strictly from identity_object_id + cut_descriptor_id
   - Tier 3 + quality consumption gated on valid scope

4) DuplicateCluster v1.0
   - Deterministic graph-based clustering
   - Explicit transitivity rules
   - Cluster-level UNKNOWN + blockers

5) CorrectionPlan v1.0 (DRY-RUN ONLY)
   - Deterministic plan hashing
   - Evidence + policy binding
   - Approval-gated actions only
   - Reversibility guaranteed
   - NO filesystem mutations

────────────────────────────────────────
EXPLICIT NON-GOALS
────────────────────────────────────────

• Do NOT resolve identity
• Do NOT rank or assess quality
• Do NOT execute filesystem operations
• Do NOT infer truth from filenames, metadata, logs, or advisory output
• Do NOT use best-effort parsing or fallback logic

UNKNOWN is preferred over guessing.
Silence is forbidden — emit UNKNOWN with blockers instead.

────────────────────────────────────────
INPUTS (EXPECTED TO EXIST)
────────────────────────────────────────

• EvidenceObjects + EvidenceSnapshots (Subsystem 1)
• IdentityObjects + stop-states + cut descriptors (Subsystem 2)
• QualityObjects + comparison outcomes (Subsystem 3)
• PolicySnapshot
• ToolchainManifest

────────────────────────────────────────
OUTPUTS (SCHEMA-VALID ONLY)
────────────────────────────────────────

• DuplicateObject v1.0
• MislabelObject v1.0
• DuplicateCluster v1.0
• CorrectionPlan v1.0 (dry-run only)

Missing required fields, invalid schema_version, or missing snapshot
bindings MUST hard-fail.

────────────────────────────────────────
READY STATE
────────────────────────────────────────

Proceed with implementation.
Escalate to design chat only via the defined rule.
