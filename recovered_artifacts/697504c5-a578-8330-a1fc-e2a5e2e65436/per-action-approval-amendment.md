# Historical source — per-action-approval-amendment.md

## 94780f9a-61d5-4920-890f-a20071369354

"5) Still blocked: required 5a amendment (mandatory)
To proceed with implementing ApprovalRecord (and to fully validate it), Subsystem 5a must explicitly define one of the following:
Amendment needed for per-action approval


Add action_id (required) to every Plan action, or define that action_ids[] are canonical indices.


Amendment needed for “computed plan hash” checks in this task


Either allow binding-only validation until hashing is implemented, or define an authoritative precomputed hash artifact.


Until those amendments are locked in 5a, Subsystem 5b must not “guess” how to interpret action_ids[] or “computed hash”.
If you paste the exact amendment text you want locked into Subsystem 5a, I will immediately align:


PlanSchema (action identifiers + targets extraction semantics)


ApprovalRecordSchema (exact fields + invalidation structure)


validators + tests


and ensure every failure path emits this RejectionRecordSchema:1 consistently.
"

and you don't need to do ANYTHING after the new chat has this. I will have 5b give me the handoff to 5c

---

## e229ad8b-4b2b-4646-9690-e5cf280b0bad

You’re correct to stop on this, and your “still blocked” note is *exactly* the right kind of implementation-gate discipline.

But there’s one hard truth that follows directly from your own lock rules:

### ✅ This requires a **5a design amendment**
Because:
- 5a is **frozen**
- 5b is **implementation-only**
- and **5b must not guess** semantics (especially around `action_ids[]` and `plan_hash` validation)

So the correct move is:

1) **Pause 5b** (you already did)  
2) **Apply a minimal explicit amendment in 5a**  
3) Then **resume 5b** with no ambiguity

You asked me to provide the amendment text. I’ll give you **two tiny amendments**, each fully explicit, minimal, and sufficient. Paste these into **5a** under a clearly labeled **DESIGN AMENDMENT** section.

---

## DESIGN AMENDMENT #1 — Action identifiers are canonical

📌 **Paste into 5a** (verbatim)

```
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
```

---

## DESIGN AMENDMENT #2 — Plan hash validation mode is explicit

📌 **Paste into 5a** (verbatim)

```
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
```

---

## What happens next (and what does NOT)

You said:

> “you don't need to do ANYTHING after the new chat has this. I will have 5b give me the handoff to 5c”

That’s fine — and it’s consistent with your governance model.

### After you paste these into 5a:
- 5a becomes authoritative again (with explicit amendment)
- 5b is unblocked and can implement without guessing
- You can proceed to handoff to 5c on your side

---

### Your next action (single step)
Paste **both amendments** into **5a** under a “DESIGN AMENDMENT (LOCKED)” heading.

If you want to keep the record extra clean, add a date line like:
`Amended: 2026-01-31`

That’s it.

---

## cb031ea3-1a7a-4d22-9f8b-d9acaf222102

No.

I did **not** update the authoritative source tree in memory, and **no files were created**.

Here’s the precise state:

- Everything done in **5a** and **5b** so far is **design / specification text only**.
- No Python files, schemas, directories, or manifests have been created or implied.
- Therefore:
  - **The stored project tree remains unchanged**
  - **No memory update was appropriate or performed**
  - **There is no divergence between design intent and recorded filesystem state**

This is actually **correct behavior** under your governance rules:
- The tree is only updated when **implementation artifacts exist**
- Design-only chats must **not** mutate the recorded source tree

When you later begin **actual implementation** (e.g., creating `plan.py`, schema files, validators, tests), that is the moment when:
- The tree changes
- Memory should be updated incrementally and explicitly

If you want, when you open **5c** or start writing the first real file in **5b**, I can:
- Tell you **exactly when** a tree update should occur
- Propose a **minimal, disciplined update cadence** so memory never drifts again

But for now:  
✅ **No tree changes**  
✅ **No memory pollution**  
✅ **System state is clean**