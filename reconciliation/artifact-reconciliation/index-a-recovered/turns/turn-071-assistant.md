## Assistant

Confirmed. **Step 7 is complete.**

We will proceed with **ONE step only**.

---

## **Step 8**
**Global rule to propagate everywhere:** **Authoritative vs Descriptive Data Boundary**

This step prevents subtle drift where *descriptive* data slowly starts influencing *decisions*.

### What to add (single copy/paste block)
Post the following as a **new message** in **all subsystem chats**, exactly like the prior steps.

```
## 🔒 LOCKED GOVERNANCE ADDENDUM

AUTHORITATIVE VS DESCRIPTIVE DATA (LOCKED)

The system distinguishes data by authority class:

AUTHORITATIVE:
- EvidenceObjects and EvidenceSnapshots
- Derived objects bound to evidence (IdentityObject, QualityObject,
  DuplicateObject, ArchiveEntry, Plans, Approvals)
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

### Why this is **only** Step 8
This rule:
- closes the last major authority leak
- protects Identity, Quality, Dedupe, and Archive from metadata creep
- keeps UI- and human-facing text from becoming “soft evidence”

No other governance is introduced in this step.

---

### Done criteria for Step 8
Step 8 is complete when all subsystem chats contain that block as a new message.

When finished, say **“Step 8 done.”**

After Step 8, I will explicitly check if **anything remains** and, if not, I will say so and stop.

