## Step 4.2 (Subsystem 4): IdentityScopeKey (LOCKED)

This step **mechanically seals** the phrase you have already been using informally:

> “within identity scopes already established by Subsystem 2”

After this, Subsystem 4 will have **zero ambiguity** about *what it is allowed to compare*, *what it is allowed to group*, and *when it must stop*.

---

## Add: **IdentityScopeKey v1.0 (LOCKED)**

### Purpose

The **IdentityScopeKey** defines the *maximum comparison boundary* inside which Subsystem 4 is permitted to:

- assert Tier 3 duplicates,
- form duplicate clusters beyond Tier 1 / Tier 2,
- consume Subsystem 3 quality outputs for “keep best” planning.

It prevents:
- cross-cut leakage,
- cross-edition collapse,
- accidental quality comparison across distinct identities,
- future “helpful” but unsafe shortcuts.

---

## Definition: IdentityScopeKey

An **IdentityScopeKey** is a deterministic, opaque key derived **exclusively** from authoritative Subsystem 2 outputs.

### IdentityScopeKey Construction (LOCKED)

`identity_scope_key = HASH( identity_object_id || cut_descriptor_id )`

Where:

- `identity_object_id`
  - Comes directly from Subsystem 2 IdentityObject v1.0
- `cut_descriptor_id`
  - Canonical cut identifier from Subsystem 2 CutDescriptor v1.0
  - MUST represent the *identity-defining cut*, not encode, remaster, or release artifacts

**Hard rules:**
- No filenames
- No catalog metadata
- No quality signals
- No heuristics
- No normalization inside Subsystem 4

Subsystem 4 **never constructs** these components — it only consumes them.

---

## Validity Rules (LOCKED)

An IdentityScopeKey is considered **VALID** only if **all** are true:

1. Subsystem 2 identity stop-state is `RESOLVED`
2. `identity_object_id` is present
3. `cut_descriptor_id` is present
4. Both IDs originate from the **same PolicySnapshot lineage**

If any condition fails:
- `identity_scope_key` MUST be treated as **INVALID**
- Tier 3 duplicate evaluation is **forbidden**
- Quality-based selection is **forbidden**

---

## Identity Scope Classification (LOCKED)

Subsystem 4 MUST classify identity scope status explicitly:

- `SCOPE_VALID`
- `SCOPE_INVALID_IDENTITY_NOT_RESOLVED`
- `SCOPE_INVALID_CUT_UNDEFINED`
- `SCOPE_INVALID_POLICY_MISMATCH`

This classification MUST appear in:
- DuplicateObject (if Tier 3 attempted or blocked)
- DuplicateCluster
- CorrectionPlan preconditions

---

## Permitted Operations by Scope State (LOCKED)

### When `SCOPE_VALID`

Subsystem 4 MAY:

- evaluate Tier 3 duplicates,
- cluster files beyond pairwise Tier 1 / Tier 2,
- consume Subsystem 3 QualityObjects for redundancy planning,
- emit “keep best” plans (subject to Decision Preconditions).

---

### When `SCOPE_INVALID_*`

Subsystem 4 MAY ONLY:

- evaluate Tier 1 (byte-identical) duplicates,
- evaluate Tier 2 (stream-identical) duplicates,
- emit DuplicateObjects with `state=UNKNOWN` where applicable,
- emit MislabelObjects with `state=UNKNOWN`,
- emit blocker-gated CorrectionPlans requiring human intervention.

Subsystem 4 MUST NOT:

- assert Tier 3 duplicates,
- infer content equivalence,
- compare PQ/EC values,
- select a preferred version.

---

## Identity Scope Isolation Rule (LOCKED)

Subsystem 4 MUST NEVER compare, cluster, or rank files across different IdentityScopeKeys.

Explicitly forbidden:

- same title/year, different cuts
- same cut name string, different canonical cut descriptor
- identity resolved under different policy snapshots

**If two files have different IdentityScopeKeys → they are out of scope for Tier 3 and quality comparison, regardless of similarity.**

---

## Identity Scope Usage Requirements (LOCKED)

Whenever Subsystem 4 emits an object that depends on identity scope, it MUST:

- include `identity_scope_key`
- include `identity_scope_status`
- include blockers if status ≠ `SCOPE_VALID`

Applies to:

- DuplicateObject (Tier 3 only)
- DuplicateCluster
- CorrectionPlan items that imply “which to keep”

---

## Identity Scope Failure Handling (LOCKED)

If an operation *would* require a valid IdentityScopeKey but none exists:

Subsystem 4 MUST:

1. halt that operation,
2. set result state to `UNKNOWN`,
3. add one of:
   - `BLOCK_IDENTITY_NOT_RESOLVED`
   - `BLOCK_CUT_DESCRIPTOR_MISSING`
   - `BLOCK_POLICY_FAMILY_MISMATCH`
4. continue evaluating other **scope-independent** rules (Tier 1 / Tier 2, mislabel detection).

No partial Tier 3 logic is allowed.

---

## Determinism & Canonicalization (LOCKED)

- `identity_scope_key` MUST be computed using canonical ID ordering.
- Hash function MUST be policy-approved and versioned.
- The same `(identity_object_id, cut_descriptor_id)` pair MUST always produce the same key across runs and machines.

---

## Completeness Rule (LOCKED)

If Subsystem 4 evaluates a file pair where Tier 3 *would* normally apply but the IdentityScopeKey is invalid, the system MUST still emit:

- a DuplicateObject with:
  - `tier=TIER_3`
  - `state=UNKNOWN`
  - explicit blockers
- not silence.

---

### ✅ Step 4.2 Status

**IdentityScopeKey is now fully locked.**

- No ambiguity
- No leakage
- No future reinterpretation
- Matches Subsystems 1–3 rigor exactly

---

### Next Step (4.3)

**DuplicateCluster v1.0 + Transitivity Rules (LOCKED)**  
This is the last *structural* gap in Subsystem 4.

After that:
- Step 4.4: Stop-State Compliance Mapping
- Then a final “forensic sweep” for any remaining edge cases

When we finish those, I will be able to say — truthfully — that there is **nothing left to suggest or question** in Subsystem 4.