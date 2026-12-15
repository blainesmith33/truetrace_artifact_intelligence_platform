## Original message d6db2930-dc1a-450b-8ae2-f30fd13d16b1

## 🔧 DESIGN AMENDMENT (LOCKED) — SUBSYSTEM 5 ACTION IDENTIFIERS

Problem:
ApprovalRecord must be able to approve specific actions within a Plan
without ambiguity.

Amendment (LOCKED):
Every action entry in Plan.actions[] MUST include a required field:

- action_id (string)

Constraints:
- action_id MUST be unique within the Plan.
- action_id MUST be stable under canonical serialization (no implicit indices).
- ApprovalRecord.action_ids[] MUST reference these action_id values.
- If any referenced action_id does not exist in the Plan, approval validation
  MUST hard-fail and emit a RejectionRecord.

Rationale:
This prevents index-based ambiguity and guarantees plan-scoped action selection.

---

## Original message d4ca54c6-ce28-40e8-8a8a-62ad3bf44b30

## 🔧 DESIGN AMENDMENT (LOCKED) — PLAN HASH VALIDATION MODES

Problem:
Subsystem 5 must bind approvals to plan_hash, but implementation may occur
before hashing is available everywhere.

Amendment (LOCKED):
Subsystem 5 validation SHALL support two explicit modes:

MODE A — HASH-ENFORCED (default):
- Plan.plan_hash MUST equal hash(canonical_plan_payload).
- ApprovalRecord.plan_hash MUST equal Plan.plan_hash.
- Any mismatch => hard-fail + RejectionRecord.

MODE B — HASH-DEFERRED (implementation bootstrap only):
- Plan.plan_hash MUST be present as a placeholder field, but Plan validation
  does not recompute the hash.
- ApprovalRecord.plan_hash MUST exactly match Plan.plan_hash.
- This mode MAY be used only until plan hashing implementation is completed,
  after which MODE A becomes mandatory.

In both modes:
- plan_hash is REQUIRED
- approvals remain plan-specific and snapshot-bound
- any evidence/policy/artifact change invalidates approval

Rationale:
Allows early implementation without guessing “computed hash” behavior while
preserving strict binding semantics.