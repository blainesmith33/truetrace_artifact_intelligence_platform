## Assistant

Confirmed. **Step 3 is complete.**

We will proceed with **ONE step only**.

---

## **Step 4**
**Global rule to propagate everywhere:** **Evidence Snapshot Binding Is Mandatory for Persistence**

This step ensures that *nothing* persisted can later be reinterpreted against a different evidence set.

### What to add (single copy/paste block)
Post the following as a **new message** in each subsystem chat (Subsystems **2–8**), exactly like the prior steps.

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

EVIDENCE SNAPSHOT BINDING (LOCKED)

Any persisted artifact that represents a conclusion, comparison, plan,
approval, or catalog output MUST bind to an immutable evidence_snapshot_id.

This includes (non-exhaustive):
- IdentityObjects
- QualityObjects
- DuplicateObjects
- Correction / Naming / Edit Plans
- ApprovalRecords
- ArchiveEntries
- AdvisoryPackets (when referencing authoritative results)

Artifacts MUST reference evidence only by:
- evidence_snapshot_id
- evidence_id (directly or via the snapshot)

Artifacts MUST NOT:
- depend on “current state” evidence
- reinterpret or re-evaluate evidence at read time
- mix evidence from multiple snapshots

If evidence_snapshot_id is missing, mismatched, or unresolved, the artifact
is INVALID and MUST hard-fail.
```

### Why this is **only** Step 4
This rule:
- freezes conclusions to a specific evidence universe
- prevents “approval drift”
- prevents quiet recomputation
- enforces forensic replayability

No other governance is introduced in this step.

---

### Done criteria for Step 4
Step 4 is complete when Subsystems **2, 3, 4, 5, 6, 7, and 8** each contain that block as a new message.

When finished, say **“Step 4 done.”**  
I will then give you **Step 5** — one step only, same pace.

