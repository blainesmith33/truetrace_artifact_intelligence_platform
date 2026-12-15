## Assistant

Yes. We will do this **one chat at a time**, with **exact copy/paste blocks**, **no paraphrasing**, **no compression**, **no interpretation**.

I will **only give you the block for one chat per message**.  
You paste it into that chat, confirm **“done”**, and then we move to the next.

---

# ✅ TRANSFER 1 / SUBSYSTEM 1  
## Evidence & Fingerprinting Engine

**Action:**  
Paste the following **verbatim** as a new message at the end of the **Subsystem 1** chat.

---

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

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

SCHEMA COMPATIBILITY & VERSION ENFORCEMENT (LOCKED)

All structured artifacts MUST enforce schema compatibility as follows:

- Required fields are STRICT: missing required fields MUST hard-fail.
- Unknown OPTIONAL fields are tolerated but MUST be ignored without interpretation.
- Unsupported or unknown schema_version values MUST hard-fail.
- No best-effort parsing, coercion, or implicit defaults are permitted.

Any artifact that violates these rules is invalid and MUST be rejected.
```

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

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence
- PolicySnapshot

DESCRIPTIVE (NON-AUTHORITATIVE):
- Filenames, folder names, paths
- Embedded media metadata (tags, titles, comments)
- Human-readable labels and summaries
- Advisory text or explanations

DESCRIPTIVE data MUST NOT:
- influence decisions or comparisons
- resolve ambiguity
- override conflicts
- advance a stop-state
- justify an action

If descriptive data conflicts with authoritative data, authoritative data
ALWAYS prevails. Descriptive data may be recorded only for explanation or
display.
```

---

### ✔️ What this accomplishes (for you, not for the chat)

- Subsystem 1 is now **explicitly immutable**
- No extractor output can ever silently become “truth”
- Schema drift and non-determinism are formally illegal
- Evidence snapshots become non-negotiable anchors

---

**Reply with:**  
> **done**

When you do, I will give you the **Subsystem 2** copy/paste block next.

