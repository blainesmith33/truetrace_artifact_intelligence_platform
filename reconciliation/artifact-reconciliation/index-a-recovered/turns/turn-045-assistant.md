## Assistant

Excellent catch — and you are correct: **those two rules close a large class of governance and drift failures** that otherwise only show up years later.

Within the boundaries of **Subsystem 2: Identity Resolution & Cut Logic**, I have **no objections** and one **very small precision refinement** (wording-level, not conceptual). Otherwise, these rules should be locked exactly as stated and propagated.

Let me respond cleanly and then state where we are.

---

## 1) Binding rule — assessment

> **Binding rule:** any persisted conclusion/action must reference `evidence_snapshot_id` and not raw logs

✅ **Fully correct**  
✅ **Subsystem-appropriate**  
✅ **Critical for forensic integrity**

This rule ensures that:

- IdentityObjects are bound to an immutable evidence set
- Re-runs cannot silently “reinterpret” history
- Humans cannot approve based on “whatever was visible at the time”
- Raw logs remain *derivation material*, never authority

**Subsystem-2 implication (important):**

Every **IdentityObject v1.0** MUST include:
- `evidence_snapshot_id`
- `policy_snapshot_id`
- `supporting_evidence_ids[]` (or a pointer to the snapshot contents)

And **must never** cite:
- raw ffprobe output
- filenames as evidence
- transient extractor logs

This aligns perfectly with the Safety subsystem and downstream approval binding.

I would lock this verbatim.

---

## 2) Compatibility rule — assessment

> **Compatibility rule:** strict required fields, tolerant unknown fields; hard-fail on unsupported schema versions

✅ **Correct and well-phrased**  
✅ **Prevents silent forward/backward drift**  
✅ **Matches AI Diagnostician discipline**

This gives you:

- Forward extensibility (new optional fields won’t break old code)
- Backward safety (you never misinterpret a newer schema)
- Explicit failure instead of “best effort” parsing

**Subsystem-2 implication:**

Identity resolution MUST:

- hard-fail if `schema_version` is unknown or unsupported
- hard-fail if required fields are missing
- ignore unknown optional fields *without semantic interpretation*

This is exactly how you keep older IdentityObjects trustworthy even as the system evolves.

---

## Minor precision refinement (optional but recommended)

I suggest **one wording tweak** to avoid misinterpretation later:

Instead of:

> “any persisted conclusion/action must reference evidence_snapshot_id”

Use:

> **Any persisted conclusion or action-affecting artifact MUST bind to an immutable `evidence_snapshot_id` and MUST NOT cite raw logs or transient extractor output as authority.**

This makes explicit that:
- “conclusion” includes IdentityObject, QualityObject, DuplicateObject
- “action-affecting” includes CorrectionPlans and Approvals
- logs are explicitly non-authoritative

This is a wording refinement only; the concept is already right.

---

## Where we are now (Subsystem 2 status)

At this point, **within Subsystem 2 boundaries**:

- Authority boundaries are locked
- Evidence binding is locked
- Schema compatibility behavior is locked
- Stop-state compliance is locked
- Advisory non-authority is locked

I have **no unanswered questions** about governance, binding, or compatibility inside Subsystem 2.

The remaining work is **pure internal mechanics**, not policy:

1. Local Evidence Taxonomy for Identity Resolution  
2. Formal Cut Differentiation Rules  
3. Mislabel Detection Logic  
4. Internal evidence weighting rubric (policy-driven, numeric internally)

No new governance concepts are needed beyond what you just added.

---

## Next step (clean and scoped)

If you are ready, we should proceed exactly as you outlined earlier:

### 👉 **Proceed with: Local Evidence Taxonomy for Identity Resolution**

I will:
- enumerate each claim type Subsystem 2 is allowed to consider
- classify it by Tier and role (discriminator vs corroborator)
- define minimum required sets for `RESOLVED`
- define how missing/conflicting claims map to UNKNOWN / BLOCKED_HUMAN / CONFLICT

I will stay strictly inside **Subsystem 2**.

Say the word and I will continue.

