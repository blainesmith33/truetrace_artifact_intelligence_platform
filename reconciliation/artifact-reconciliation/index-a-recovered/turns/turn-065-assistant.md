## Assistant

Confirmed. **Step 4 is complete.**

We will proceed with **ONE step only**.

---

## **Step 5**
**Global rule to propagate everywhere:** **Approval Invalidation on Evidence or Policy Change**

This step ensures approvals can **never** be reused when the underlying basis changes.

### What to add (single copy/paste block)
Post the following as a **new message** in each subsystem chat where approvals, plans, or action-affecting outputs exist (Subsystems **5, 6, 7**; and **2–4, 8** if they reference approvals).

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

APPROVAL INVALIDATION ON CHANGE (LOCKED)

Any approval, consent, or authorization is valid ONLY for the exact
combination of:
- plan_id and plan_hash
- evidence_snapshot_id
- policy_snapshot_id

If ANY of the above changes, the approval is AUTOMATICALLY INVALIDATED.

Invalidation triggers include (non-exhaustive):
- evidence added, removed, or modified
- policy snapshot change
- plan regeneration or edit
- schema version change affecting the artifact

Approvals MUST NOT carry forward.
Any attempt to execute or rely on an invalidated approval MUST hard-fail.
```

### Why this is **only** Step 5
This rule alone:
- prevents approval reuse
- prevents silent scope expansion
- preserves human authority
- guarantees reversibility and auditability

No other governance is introduced in this step.

---

### Done criteria for Step 5
Step 5 is complete when the relevant subsystem chats contain that block as a new message.

When finished, say **“Step 5 done.”**  
I will then give you **Step 6** — one step only, same pace.

