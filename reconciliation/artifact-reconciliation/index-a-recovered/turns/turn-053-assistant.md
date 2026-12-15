## Assistant

Understood. We will do **one step only** right now.

## Step 1
**Global rule to propagate everywhere:** **No raw logs as authority**

### What to add (single copy/paste block)
Paste this **verbatim** into each subsystem chat (Subsystems 2–8), in the “LOCKED / Governance / Invariants” section near the top:

**NO RAW LOGS AS AUTHORITY (LOCKED)**  
Raw logs, console output, transient extractor output, and filenames are **derivation material only** and MUST NOT be cited as authoritative evidence.  
All persisted conclusions, comparisons, plans, and approvals MUST cite only:  
- `evidence_snapshot_id` (immutable binding)  
- `policy_snapshot_id`  
- EvidenceObjects by `evidence_id` (directly or via the snapshot)  
Any output that depends on raw logs as authority is invalid and MUST hard-fail.

### Done criteria for Step 1
Step 1 is complete when Subsystems **2, 3, 4, 5, 6, 7, and 8** each contain that block.

When you’re ready, say **“Step 1 done”**, and I will give you **Step 2** (and only Step 2).

