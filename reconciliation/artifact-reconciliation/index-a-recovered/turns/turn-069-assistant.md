## Assistant

Confirmed. **Step 6 is complete.**

We will proceed with **ONE step only**.

---

## **Step 7**
**Global rule to propagate everywhere:** **Determinism Envelope & Reproducibility**

This step ensures everyone agrees on **what “same inputs” actually means**, so results are reproducible and explainable across time and platforms.

### What to add (single copy/paste block)
Post the following as a **new message** in **all subsystem chats**, exactly like the prior steps.

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

DETERMINISM ENVELOPE & REPRODUCIBILITY (LOCKED)

System outputs are guaranteed deterministic ONLY when all of the following
inputs are identical:

- file bytes (or authoritative file_hash)
- extractor binaries and configs (by binary_hash + config_hash)
- schema versions for all referenced artifacts
- policy_snapshot_id
- evidence_snapshot_id
- model hashes (if any ML components are used)
- advisory retrieval_set_id (if advisory output is referenced)

Any change to any element of this envelope constitutes a NEW evaluation and
MUST produce new artifact IDs.

Artifacts MUST record all elements of the determinism envelope they depend on.
Results produced outside a matching envelope MUST NOT be compared as equivalent.
```

### Why this is **only** Step 7
This rule:
- prevents “same file, different answer” confusion
- explains cross-platform variance explicitly
- makes audits and replays defensible
- aligns with forensic reproducibility standards

No other governance is introduced in this step.

---

### Done criteria for Step 7
Step 7 is complete when all subsystem chats contain that block as a new message.

When finished, say **“Step 7 done.”**

I will then give you **Step 8** — one step only, same pace.

