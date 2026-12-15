## Assistant

Below is a **LOCKED, additive patch** to **Subsystem 7 (Content Filtering & Editing)**.  
It is written to be **canonical, non-ambiguous, and enforcement-ready**, and it preserves Subsystem 3’s sole authority over PQ/EC.

---

## Subsystem 7 Patch  
### Add: **Quality Preservation Constraint (LOCKED)**

#### Authority Boundary (Non-Negotiable)

Subsystem 7 **MUST NOT** assert, imply, or market any content filtering or editing action as an improvement to **Perceptual Quality (PQ)** or **Error/Completeness (EC)** unless **all** of the following conditions are met:

1. **Measurable Local Evidence**
   - The claimed improvement is backed by **observable, local playback evidence**  
     (e.g., defect removal demonstrable in decoded frames or audio samples).
   - Subjective descriptions (“cleaner,” “better flow,” “less distracting”) are **invalid** as PQ evidence.

2. **Explicit Separation of Concerns**
   - The proposal explicitly states that **Subsystem 3 (Quality Assessment PQ/EC)** remains the **sole authoritative evaluator** of quality.
   - Subsystem 7 may only *request* re-assessment; it may never *declare* the outcome.

3. **Re-Assessment Requirement**
   - Any claim that editing affects PQ or EC **automatically triggers** a new Subsystem 3 assessment.
   - Until re-assessment completes, **no quality claims are permitted** in plans, summaries, or approvals.

Failure to meet **any** of the above conditions results in a **hard rejection** of the quality claim.

---

#### Default Stance (Enforced)

- **Editing does not improve quality by default.**
- Content filtering or editing:
  - **Changes identity**, or
  - **Produces a new derivative artifact**
- Neither case constitutes a quality upgrade without formal re-assessment.

All Subsystem 7 outputs must therefore assume:

> “This action modifies content or produces a new artifact; it does not upgrade PQ or EC unless re-evaluated by Subsystem 3.”

---

#### Prohibited Assertions (Explicit)

Subsystem 7 **MUST NOT**:

- Claim higher PQ due to:
  - removal of scenes
  - muting audio segments
  - skipping content
  - masking or blurring
- Compare edited outputs against originals using PQ language
- Use quality terminology outside of **purely descriptive playback effects**

Violations are treated as **authority escalation errors**.

---

#### Allowed Language (Strict)

Subsystem 7 **MAY** state:

- “This edit removes specified content.”
- “This edit may reduce exposure to undesired material.”
- “This edit alters playback experience without asserting quality change.”
- “Quality impact is unknown until re-assessed.”

Subsystem 7 **MAY NOT** state:

- “Improves visual quality”
- “Improves audio quality”
- “Fixes defects” (unless defects are **measured and re-assessed**)

---

#### Enforcement Hooks (Implementation Guidance)

- Any EditedOutputPlan containing PQ/EC language must:
  - include a `requires_quality_reassessment = true` flag, or
  - be rejected at validation time.
- Human approval UI must:
  - display a warning if quality claims are present without Subsystem 3 output.
- Audit logs must record:
  - attempted quality assertions
  - whether re-assessment occurred
  - final authoritative PQ/EC source

---

#### Resulting Guarantees

This constraint ensures:

- Quality authority remains **centralized and monotonic**
- Editing convenience cannot masquerade as quality enhancement
- New artifacts do not silently outrank originals
- Human reviewers are never misled by softened language
- The system preserves forensic honesty under all editing workflows

---

If you want to continue hardening Subsystem 7, the remaining high-value additions are:

- **Identity Transition Rules** (when edits create a new identity vs. a derivative-only artifact)  
- **Approval UX Warnings** (mandatory phrasing humans must acknowledge)

Say which one you want next.

