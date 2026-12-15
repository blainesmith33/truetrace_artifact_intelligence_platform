## Assistant

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM** is now treated as **globally binding** and **superseding** for **Subsystem 7 (Content Filtering & Editing)**, consistent with how it already applies to Subsystems 1–6 and 8.

Below is the **explicit integration and enforcement statement** for Subsystem 7. This is additive, not interpretive.

---

## Subsystem 7 Governance Binding  
### 🔒 NO RAW LOGS AS AUTHORITY (LOCKED)

#### Scope of Enforcement

This addendum applies to **all Subsystem 7 artifacts**, including but not limited to:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Dry-run edit proposals
- Human approval packets
- Advisory-derived suggestions surfaced for review
- Audit and explanation outputs

---

#### Authority Rule (Non-Negotiable)

Subsystem 7 **MUST NOT** treat the following as authoritative evidence:

- Raw logs
- Console output
- Transient extractor output
- Filenames
- Inline ffmpeg output
- Player debug traces

These are **derivation material only**.

---

#### Required Evidence Binding (LOCKED)

All persisted Subsystem 7 outputs **MUST cite only**:

- `evidence_snapshot_id` (immutable binding)
- `policy_snapshot_id`
- `EvidenceObjects` by `evidence_id`
  - either directly
  - or via the bound evidence snapshot

This applies to:

- Every `EditTimeline` event
- Every `EditedOutputPlan` operation
- Every justification shown to a human approver

---

#### Hard-Fail Conditions

Subsystem 7 **MUST hard-fail** if:

- An edit event is justified solely by:
  - raw log excerpts
  - console messages
  - tool stdout/stderr
  - filename heuristics
- A plan or approval references:
  - “as seen in logs”
  - “ffmpeg reported…”
  - “player output shows…”
  without an associated `evidence_id`
- Advisory suggestions are promoted without binding to EvidenceObjects

Failure is **structural**, not recoverable by warning.

---

#### Advisory Interaction Clarification

When Subsystem 8 contributes to Subsystem 7:

- Advisory material may reference raw logs internally
- **Subsystem 7 outputs may not**
- Advisory suggestions **must be re-grounded** into EvidenceObjects
  - or remain flagged as *non-authoritative* and unexecutable

No exception path exists.

---

#### Human Approval Safety

Human approval UIs **MUST**:

- Display only:
  - EvidenceObjects
  - EvidenceSnapshot references
  - PolicySnapshot references
- Never surface raw logs as justification text
- Reject approvals if authoritative bindings are missing

A human **cannot approve** an edit that the system itself cannot justify under this rule.

---

#### Resulting Guarantees

This enforcement ensures:

- Subsystem 7 remains forensic, not operationally convenient
- Editing decisions are explainable years later
- Advisory intelligence cannot smuggle authority through logs
- Approval records are legally and technically defensible
- Editing workflows cannot corrupt the evidentiary chain

---

**Status:** LOCKED  
**Applies to:** All current and future Subsystem 7 functionality  
**Override:** None permitted

If you want to proceed, the only remaining hardening vectors for Subsystem 7 are:

1. **Identity Fork Rules** (when an edit becomes a new identity vs. a derivative artifact), or  
2. **Evidence Class Definitions for Editing** (what *counts* as admissible evidence for skip/mute decisions)

State which one you want to lock next.

