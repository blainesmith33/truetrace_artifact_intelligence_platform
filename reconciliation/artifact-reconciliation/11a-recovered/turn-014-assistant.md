## Assistant

Acknowledged. This **🔒 LOCKED GOVERNANCE ADDENDUM — EVIDENCE SNAPSHOT BINDING** is now **globally authoritative** and **explicitly enforced within Subsystem 7 (Content Filtering & Editing)**. What follows is the **formal, additive binding**—precise, non-interpretive, and enforcement-ready.

---

## Subsystem 7 Governance Binding  
### 🔒 EVIDENCE SNAPSHOT BINDING (LOCKED)

#### Scope of Enforcement

This addendum applies to **all persisted Subsystem 7 artifacts**, without exception, including but not limited to:

- `EditTimeline v1.0`
- `EditedOutputPlan v1.0`
- Dry-run edit proposals
- Human approval packets
- Audit and explanation records
- Any Subsystem 7 output that references identity, quality, duplication, or policy conclusions

---

#### Mandatory Binding Rule (Non-Negotiable)

Any Subsystem 7 artifact that represents a **conclusion, comparison, plan, or approval**  
**MUST bind to exactly one immutable**:

- `evidence_snapshot_id`

This binding is **required at creation time**, **validated at persistence**, and **re-validated at approval**.

---

#### Permitted Evidence References (Exclusive)

Subsystem 7 artifacts **MUST reference evidence only via**:

- `evidence_snapshot_id`
- `evidence_id`
  - either directly
  - or indirectly via the bound snapshot

No other evidence reference mechanism is permitted.

---

#### Explicit Prohibitions

Subsystem 7 artifacts **MUST NOT**:

- Depend on “current state” or live evidence
- Re-evaluate, reinterpret, or refresh evidence at read time
- Mix EvidenceObjects from multiple snapshots
- Implicitly widen or narrow the evidence set after creation
- Substitute filenames, logs, or tool output for EvidenceObjects

Any such behavior constitutes a **structural violation**.

---

#### Snapshot Integrity Enforcement

An artifact is **INVALID and MUST hard-fail** if:

- `evidence_snapshot_id` is missing
- `evidence_snapshot_id` does not resolve to a known immutable snapshot
- Referenced `evidence_id` values are not members of the snapshot
- Multiple snapshots are referenced
- Snapshot integrity status is unknown or failed

Failure is **terminal**, not recoverable by warning or fallback.

---

#### Advisory Interaction (Subsystem 8)

- AdvisoryPackets that reference authoritative Subsystem 7 results:
  - **MUST bind to the same `evidence_snapshot_id`**
- Advisory material that cannot bind to a snapshot:
  - may exist only as **non-authoritative, non-executable commentary**
  - must not be promoted into Subsystem 7 artifacts

No advisory exception path exists.

---

#### Human Approval Safety

Approval UIs **MUST**:

- Display the bound `evidence_snapshot_id`
- Prevent approval if snapshot binding is missing, unresolved, or invalid
- Guarantee the human is approving **exactly the evidence state analyzed**

A human **cannot approve** a plan whose evidence could later change.

---

#### Resulting Guarantees

This enforcement ensures:

- Temporal immutability of editing decisions
- Forensic traceability years later
- Immunity to evidence drift
- Deterministic replays and audits
- Absolute separation between analysis-time truth and runtime convenience

---

**Status:** LOCKED  
**Applies to:** All Subsystem 7 persisted artifacts  
**Override:** None permitted

At this point, **Subsystem 7 is fully governed**. The only remaining items, if you want absolute completeness, are *not governance* but *definition*:

1. **Identity Fork vs. Derivative Artifact Rules** (when an edit creates a new identity)  
2. **Admissible Evidence Classes for Editing** (what qualifies as valid evidence for skip/mute decisions)

Both are optional; neither affects safety correctness.

State whether you want to lock either—or declare Subsystem 7 complete.

